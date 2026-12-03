import SwiftUI
import UIKit

// MARK: - Settings model (values live in the web app; this mirrors and edits them)

struct ThemeChoice: Identifiable {
    let id: String
    let name: String
    let bg: String
    let ink: String
    let hl: String
}

struct FontChoice: Identifiable {
    var id: String { key }
    let key: String
    let name: String
}

struct TrickyWord: Identifiable {
    var id: String { word }
    let word: String
    let count: Int
}

@available(iOS 26.0, *)
final class SettingsModel: ObservableObject {
    weak var shell: ShellController?

    @Published var speed: Double = 1
    @Published var theme = "auto"
    @Published var bg = Color.black
    @Published var ink = Color.white
    @Published var hl = Color.yellow
    @Published var font = "Andika"
    @Published var size: Double = 1
    @Published var space: Int = 1
    @Published var bold = true
    @Published var goal = 3
    @Published var lock = true
    @Published var tricky: [TrickyWord] = []
    @Published var sync = ""
    @Published var themes: [ThemeChoice] = []
    @Published var fonts: [FontChoice] = []
    @Published var backupCode = ""
    @Published var backupMsg = ""
    @Published var restoreCode = ""
    @Published var restoreMsg = ""
    @Published var restoreOK = true

    static let themeOrder = ["auto", "light", "dark", "night", "day", "mint", "sky", "lavender", "forest"]
    static let fontOrder = ["Andika", "Atkinson", "Lexend", "OpenDyslexic", "ComicNeue", "system"]

    init(shell: ShellController, data: [String: Any]) {
        self.shell = shell
        load(data)
    }

    func load(_ d: [String: Any]) {
        speed = d["speed"] as? Double ?? 1
        goal = d["goal"] as? Int ?? 3
        lock = d["lock"] as? Bool ?? true
        sync = d["sync"] as? String ?? ""
        if let look = d["look"] as? [String: Any] {
            theme = look["theme"] as? String ?? "auto"
            font = look["font"] as? String ?? "Andika"
            size = look["size"] as? Double ?? 1
            space = look["space"] as? Int ?? 1
            bold = look["bold"] as? Bool ?? true
            bg = Color(hexString: look["bg"] as? String) ?? (theme == "auto" ? Color(.systemBackground) : .black)
            ink = Color(hexString: look["ink"] as? String) ?? Color(.label)
            hl = Color(hexString: look["hl"] as? String) ?? .yellow
        }
        if let t = d["themes"] as? [String: [String: Any]] {
            themes = SettingsModel.themeOrder.compactMap { k in
                guard let v = t[k] else { return nil }
                return ThemeChoice(id: k, name: v["name"] as? String ?? k, bg: v["bg"] as? String ?? "", ink: v["ink"] as? String ?? "", hl: v["hl"] as? String ?? "")
            }
        }
        if let f = d["fonts"] as? [String: String] {
            fonts = SettingsModel.fontOrder.compactMap { k in f[k].map { FontChoice(key: k, name: $0.replacingOccurrences(of: #" \(.*\)"#, with: "", options: .regularExpression)) } }
        }
        if let list = d["tricky"] as? [[Any]] {
            tricky = list.compactMap { e in
                guard e.count == 2, let w = e[0] as? String else { return nil }
                return TrickyWord(word: w, count: (e[1] as? Int) ?? 1)
            }
        }
    }

    func reload() {
        shell?.web.evaluateJavaScript("LR.settings()") { [weak self] value, _ in
            guard let s = value as? String, let data = s.data(using: .utf8),
                  let obj = try? JSONSerialization.jsonObject(with: data) as? [String: Any] else { return }
            self?.load(obj)
        }
    }

    /// Sends one setting to the page.
    func send(_ key: String, _ value: Any, refresh: Bool = false) {
        guard let data = try? JSONSerialization.data(withJSONObject: [value]),
              var frag = String(data: data, encoding: .utf8) else { return }
        frag.removeFirst(); frag.removeLast()
        shell?.web.evaluateJavaScript("LR.set('\(key)', \(frag))") { [weak self] _, _ in
            if refresh { self?.reload() }
        }
    }

    func cmd(_ name: String, refresh: Bool = true) {
        shell?.web.evaluateJavaScript("LR.cmd('\(name)')") { [weak self] _, _ in
            if refresh { self?.reload() }
        }
    }

    func bind<T>(_ kp: ReferenceWritableKeyPath<SettingsModel, T>, _ key: String, refresh: Bool = false,
                 encode: @escaping (T) -> Any = { $0 }) -> Binding<T> {
        Binding(get: { self[keyPath: kp] },
                set: { v in self[keyPath: kp] = v; self.send(key, encode(v), refresh: refresh) })
    }

    func makeBackup() {
        shell?.jsAsync("return await LR.backup()") { [weak self] v in
            guard let self, let code = v as? String else { return }
            self.backupCode = code
            UIPasteboard.general.string = code
            self.backupMsg = "Copied. Paste it somewhere safe, like a message to yourself."
        }
    }

    func restore() {
        let code = restoreCode
        shell?.jsAsync("return await LR.restore(code)", args: ["code": code]) { [weak self] v in
            guard let self else { return }
            if (v as? String) == "ok" {
                self.restoreOK = true
                self.restoreMsg = "Restored. The backup was combined with this device's progress."
                self.restoreCode = ""
                self.reload()
            } else {
                self.restoreOK = false
                self.restoreMsg = "That code didn't work. Check that you copied all of it."
            }
        }
    }
}

// MARK: - Settings screen

@available(iOS 26.0, *)
struct SettingsView: View {
    @ObservedObject var model: SettingsModel
    @Environment(\.dismiss) private var dismiss
    @State private var confirmClear = false
    @State private var confirmReset = false

    private let spacingNames = ["None", "Normal", "A Little More", "More", "Lots"]

    var body: some View {
        NavigationStack {
            Form {
                Section {
                    VStack(alignment: .leading, spacing: 8) {
                        HStack {
                            Text("Talking Speed")
                            Spacer()
                            Text(model.speed < 0.9 ? "Slow" : model.speed > 1.1 ? "Fast" : "Normal").foregroundStyle(.secondary)
                        }
                        Slider(value: model.bind(\.speed, "speed"), in: 0.7...1.3, step: 0.05) {
                            Text("Talking Speed")
                        } minimumValueLabel: {
                            Image(systemName: "tortoise.fill").foregroundStyle(.secondary)
                        } maximumValueLabel: {
                            Image(systemName: "hare.fill").foregroundStyle(.secondary)
                        }
                    }
                    .padding(.vertical, 4)
                    Button {
                        model.cmd("testVoice", refresh: false)
                    } label: {
                        Label("Test Sound", systemImage: "speaker.wave.2.fill")
                    }
                } header: {
                    Text("Voice")
                } footer: {
                    Text("The American voice is built into the app, so it works without the internet.")
                }

                Section {
                    LazyVGrid(columns: [GridItem(.adaptive(minimum: 62), spacing: 8)], spacing: 14) {
                        ForEach(model.themes) { t in
                            ThemeSwatch(theme: t, selected: model.theme == t.id) {
                                model.theme = t.id
                                model.send("theme", t.id, refresh: true)
                            }
                        }
                    }
                    .padding(.vertical, 8)
                    ColorPicker("Background", selection: model.bind(\.bg, "bg", refresh: true, encode: { UIColor($0).hexString }), supportsOpacity: false)
                    ColorPicker("Text", selection: model.bind(\.ink, "ink", refresh: true, encode: { UIColor($0).hexString }), supportsOpacity: false)
                    ColorPicker("Highlight", selection: model.bind(\.hl, "hl", refresh: true, encode: { UIColor($0).hexString }), supportsOpacity: false)
                } header: {
                    Text("Appearance")
                } footer: {
                    Text("Drag this sheet down halfway to see changes on the reading page.")
                }

                Section {
                    Picker("Font", selection: model.bind(\.font, "font")) {
                        ForEach(model.fonts) { f in Text(f.name).tag(f.key) }
                    }
                    VStack(alignment: .leading, spacing: 8) {
                        HStack {
                            Text("Text Size")
                            Spacer()
                            Text("\(Int((model.size * 100).rounded()))%").foregroundStyle(.secondary)
                        }
                        Slider(value: model.bind(\.size, "size"), in: 0.8...1.5, step: 0.05) {
                            Text("Text Size")
                        } minimumValueLabel: {
                            Image(systemName: "textformat.size.smaller").foregroundStyle(.secondary)
                        } maximumValueLabel: {
                            Image(systemName: "textformat.size.larger").foregroundStyle(.secondary)
                        }
                    }
                    .padding(.vertical, 4)
                    Picker("Letter Spacing", selection: model.bind(\.space, "space")) {
                        ForEach(0..<5, id: \.self) { i in Text(spacingNames[i]).tag(i) }
                    }
                    Toggle("Bold Text", isOn: model.bind(\.bold, "bold"))
                    Button("Reset Appearance") { model.cmd("resetLook") }
                }

                Section {
                    Stepper(value: model.bind(\.goal, "goal"), in: 1...5) {
                        HStack {
                            Text("Rounds Each Day")
                            Spacer()
                            Text("\(model.goal)").foregroundStyle(.secondary).monospacedDigit()
                        }
                    }
                } header: {
                    Text("Daily Goal")
                } footer: {
                    Text("A round is 8 sentences, one story with its questions, or one practice round. Meeting the goal on days in a row builds the streak.")
                }

                Section {
                    if model.tricky.isEmpty {
                        Text("No tricky words yet.").foregroundStyle(.secondary)
                    } else {
                        FlowLayout(spacing: 8) {
                            ForEach(model.tricky) { t in
                                HStack(spacing: 4) {
                                    Text(t.word)
                                    Text("×\(t.count)").foregroundStyle(.secondary)
                                }
                                .font(.subheadline.weight(.medium))
                                .padding(.horizontal, 12).padding(.vertical, 6)
                                .background(Capsule().fill(Color(.tertiarySystemFill)))
                            }
                        }
                        .padding(.vertical, 6)
                    }
                    Button("Clear List", role: .destructive) { confirmClear = true }
                        .disabled(model.tricky.isEmpty)
                        .confirmationDialog("Clear Tricky Words?", isPresented: $confirmClear, titleVisibility: .visible) {
                            Button("Clear List", role: .destructive) { model.cmd("clearTricky") }
                        } message: {
                            Text("The words leave the Practice list.")
                        }
                } header: {
                    Text("Tricky Words")
                } footer: {
                    Text("Words your child tapped for help. They appear in Practice and leave the list after being read right twice.")
                }

                Section {
                    Button {
                        model.makeBackup()
                    } label: {
                        Label("Copy Backup Code", systemImage: "doc.on.doc")
                    }
                    if !model.backupCode.isEmpty {
                        VStack(alignment: .leading, spacing: 6) {
                            Text(model.backupCode)
                                .font(.system(.caption, design: .monospaced))
                                .lineLimit(4)
                                .textSelection(.enabled)
                            Text(model.backupMsg).font(.footnote).foregroundStyle(.green)
                        }
                        ShareLink(item: model.backupCode) {
                            Label("Share Backup Code", systemImage: "square.and.arrow.up")
                        }
                    }
                    TextField("Paste a backup code to restore", text: $model.restoreCode, axis: .vertical)
                        .font(.system(.footnote, design: .monospaced))
                        .lineLimit(2...5)
                        .autocorrectionDisabled()
                        .textInputAutocapitalization(.never)
                    if !model.restoreMsg.isEmpty {
                        Text(model.restoreMsg).font(.footnote).foregroundStyle(model.restoreOK ? .green : .red)
                    }
                    Button {
                        model.restore()
                    } label: {
                        Label("Restore", systemImage: "arrow.down.circle")
                    }
                    .disabled(model.restoreCode.trimmingCharacters(in: .whitespacesAndNewlines).isEmpty)
                } header: {
                    Text("Sync and Backup")
                } footer: {
                    Text("Progress is saved on this iPhone. Use a backup code to move it to another device. Restoring combines the backup with this device's progress, so nothing learned is lost.")
                }

                Section {
                    Toggle("Hold to Open Settings", isOn: model.bind(\.lock, "lock"))
                } header: {
                    Text("Grown-Up Lock")
                } footer: {
                    Text("When on, Settings opens only after holding a button for 3 seconds.")
                }

                Section {
                    Button("Reset Stars and Progress", role: .destructive) { confirmReset = true }
                        .confirmationDialog("Reset Stars and Progress?", isPresented: $confirmReset, titleVisibility: .visible) {
                            Button("Reset", role: .destructive) { model.cmd("resetAll") }
                        } message: {
                            Text("This erases all stars, learned sentences, stories and the streak on this iPhone.")
                        }
                }
            }
            .navigationTitle("Settings")
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .confirmationAction) {
                    Button("Done", systemImage: "checkmark") { dismiss() }
                }
            }
        }
    }
}

@available(iOS 26.0, *)
struct ThemeSwatch: View {
    let theme: ThemeChoice
    let selected: Bool
    let action: () -> Void

    var body: some View {
        Button(action: action) {
            VStack(spacing: 6) {
                ZStack(alignment: .bottomTrailing) {
                    Group {
                        if theme.id == "auto" {
                            Circle().fill(LinearGradient(stops: [.init(color: Color(hexString: "#f2f2f7")!, location: 0.5),
                                                                 .init(color: .black, location: 0.5)],
                                                         startPoint: .topLeading, endPoint: .bottomTrailing))
                        } else {
                            Circle().fill(Color(hexString: theme.bg) ?? .gray)
                        }
                    }
                    .overlay(Text("Aa").font(.headline).foregroundStyle(theme.id == "auto" ? Color.gray : (Color(hexString: theme.ink) ?? .primary)))
                    .overlay(Circle().strokeBorder(Color(.separator), lineWidth: 0.5))
                    .frame(width: 48, height: 48)
                    Circle().fill(Color(hexString: theme.hl) ?? .yellow)
                        .frame(width: 13, height: 13)
                        .overlay(Circle().stroke(Color(.secondarySystemGroupedBackground), lineWidth: 2))
                }
                .padding(3)
                .overlay(Circle().strokeBorder(selected ? Color.accentColor : .clear, lineWidth: 2.5))
                Text(theme.name)
                    .font(.caption)
                    .foregroundStyle(selected ? .primary : .secondary)
                    .lineLimit(1)
            }
        }
        .buttonStyle(.plain)
        .accessibilityLabel(theme.name)
        .accessibilityAddTraits(selected ? .isSelected : [])
    }
}

// MARK: - Grown-up lock

struct GateView: View {
    var onOpen: () -> Void
    var onCancel: () -> Void
    @State private var progress: CGFloat = 0

    var body: some View {
        VStack(spacing: 14) {
            Text("Grown-Ups Only").font(.title3.bold())
            Text("Press and hold for 3 seconds to open Settings.")
                .font(.subheadline).foregroundStyle(.secondary).multilineTextAlignment(.center)
            ZStack(alignment: .leading) {
                GeometryReader { g in
                    Capsule().fill(Color.accentColor.opacity(0.35)).frame(width: g.size.width * progress)
                }
                Label("Hold to Open", systemImage: "hand.raised.fill")
                    .font(.headline)
                    .frame(maxWidth: .infinity)
            }
            .frame(height: 56)
            .background(Capsule().fill(Color(.tertiarySystemFill)))
            .clipShape(Capsule())
            .contentShape(Capsule())
            .onLongPressGesture(minimumDuration: 3, maximumDistance: 60, perform: {
                onOpen()
            }, onPressingChanged: { pressing in
                if pressing {
                    withAnimation(.linear(duration: 3)) { progress = 1 }
                } else {
                    withAnimation(.easeOut(duration: 0.2)) { progress = 0 }
                }
            })
            Button("Cancel", action: onCancel)
                .font(.headline)
                .padding(.top, 2)
        }
        .padding(.horizontal, 24)
        .padding(.top, 26)
    }
}

// MARK: - Helpers

@available(iOS 16.0, *)
struct FlowLayout: Layout {
    var spacing: CGFloat = 8

    func sizeThatFits(proposal: ProposedViewSize, subviews: Subviews, cache: inout ()) -> CGSize {
        let maxW = proposal.width ?? 320
        var x: CGFloat = 0, y: CGFloat = 0, rowH: CGFloat = 0, width: CGFloat = 0
        for v in subviews {
            let s = v.sizeThatFits(.unspecified)
            if x + s.width > maxW, x > 0 { x = 0; y += rowH + spacing; rowH = 0 }
            x += s.width + spacing
            rowH = max(rowH, s.height)
            width = max(width, x - spacing)
        }
        return CGSize(width: proposal.width ?? width, height: y + rowH)
    }

    func placeSubviews(in bounds: CGRect, proposal: ProposedViewSize, subviews: Subviews, cache: inout ()) {
        var x = bounds.minX, y = bounds.minY, rowH: CGFloat = 0
        for v in subviews {
            let s = v.sizeThatFits(.unspecified)
            if x + s.width > bounds.maxX, x > bounds.minX { x = bounds.minX; y += rowH + spacing; rowH = 0 }
            v.place(at: CGPoint(x: x, y: y), proposal: ProposedViewSize(s))
            x += s.width + spacing
            rowH = max(rowH, s.height)
        }
    }
}

extension Color {
    init?(hexString: String?) {
        guard let h = hexString, let c = UIColor(hex: h) else { return nil }
        self.init(uiColor: c)
    }
}
