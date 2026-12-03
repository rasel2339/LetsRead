import SwiftUI
import UIKit
import WebKit

// MARK: - Native shell (iOS 26+)
// The reading screens are the bundled web app. Everything around them is real UIKit / SwiftUI:
// a system tab bar, navigation bars with large titles, Liquid Glass buttons and a native Settings sheet.

@available(iOS 26.0, *)
struct NativeShell: UIViewControllerRepresentable {
    func makeUIViewController(context: Context) -> ShellController { ShellController() }
    func updateUIViewController(_ vc: ShellController, context: Context) {}
}

/// One bottom action from the web page ("I Read It!", "Skip", ...).
struct WebAction: Identifiable, Equatable {
    let id: String
    let label: String
    let icon: String
    let kind: String   // p = prominent, pg = prominent green, g = glass, gr = round glass
}

final class ActionModel: ObservableObject {
    @Published var actions: [WebAction] = []
    var onTap: (String) -> Void = { _ in }
}

@available(iOS 26.0, *)
struct ActionBar: View {
    @ObservedObject var model: ActionModel

    var body: some View {
        GlassEffectContainer(spacing: 12) {
            HStack(spacing: 12) {
                ForEach(model.actions) { a in
                    button(a)
                }
            }
        }
        .padding(.horizontal, 22)
        .animation(.smooth, value: model.actions)
    }

    @ViewBuilder func button(_ a: WebAction) -> some View {
        let symbol = ActionBar.symbol(a.icon)
        switch a.kind {
        case "gr":
            Button { model.onTap(a.id) } label: {
                Image(systemName: symbol ?? "forward.end.fill")
                    .font(.title3.weight(.semibold))
                    .frame(width: 30, height: 34)
            }
            .buttonStyle(.glass)
            .buttonBorderShape(.circle)
            .controlSize(.extraLarge)
            .accessibilityLabel(a.label)
        case "g":
            Button { model.onTap(a.id) } label: {
                label(a.label, symbol).padding(.horizontal, 4).frame(minHeight: 34)
            }
            .buttonStyle(.glass)
            .controlSize(.extraLarge)
        default:
            Button { model.onTap(a.id) } label: {
                label(a.label, symbol).frame(maxWidth: .infinity, minHeight: 34)
            }
            .buttonStyle(.glassProminent)
            .tint(a.kind == "pg" ? .green : .accentColor)
            .controlSize(.extraLarge)
        }
    }

    @ViewBuilder func label(_ text: String, _ symbol: String?) -> some View {
        HStack(spacing: 8) {
            if let s = symbol { Image(systemName: s) }
            Text(text).lineLimit(1).minimumScaleFactor(0.7)
        }
        .font(.headline)
    }

    static func symbol(_ icon: String) -> String? {
        switch icon {
        case "check": return "checkmark"
        case "play": return "play.fill"
        case "forward": return "forward.end.fill"
        case "book": return "book.fill"
        default: return nil
        }
    }
}

/// Forwards messages from the page without keeping the controller alive.
@available(iOS 26.0, *)
final class ScriptHandler: NSObject, WKScriptMessageHandler {
    weak var owner: ShellController?
    func userContentController(_ c: WKUserContentController, didReceive message: WKScriptMessage) {
        owner?.receive(message.body)
    }
}

/// A tab's page. The single web view moves into whichever tab is showing.
@available(iOS 26.0, *)
final class PageController: UIViewController {
    let tabKey: String
    weak var shell: ShellController?

    init(tab: String, title: String, shell: ShellController) {
        self.tabKey = tab
        self.shell = shell
        super.init(nibName: nil, bundle: nil)
        self.title = title
        navigationItem.largeTitleDisplayMode = .never
    }
    required init?(coder: NSCoder) { fatalError() }

    override func viewWillAppear(_ animated: Bool) {
        super.viewWillAppear(animated)
        shell?.attachWeb(to: self)
    }
}

@available(iOS 26.0, *)
final class ShellController: UITabBarController, UITabBarControllerDelegate, WKNavigationDelegate {
    static let tabs = ["sentences", "stories", "tricky"]

    let web: WKWebView
    private let handler: ScriptHandler
    private let actionModel = ActionModel()
    private var actionHost: UIHostingController<ActionBar>!
    private var pages: [PageController] = []
    private var lastUI: [String: Any] = [:]
    private var stars = 0
    private var lockOn = true
    private var started = false
    private var pageColor = UIColor.systemBackground

    init() {
        let config = WKWebViewConfiguration()
        config.allowsInlineMediaPlayback = true
        config.mediaTypesRequiringUserActionForPlayback = []
        config.websiteDataStore = .default()
        let h = ScriptHandler()
        config.userContentController.add(h, name: "lr")
        handler = h
        web = WKWebView(frame: .zero, configuration: config)
        super.init(nibName: nil, bundle: nil)
        handler.owner = self
    }
    required init?(coder: NSCoder) { fatalError() }

    override func viewDidLoad() {
        super.viewDidLoad()
        delegate = self
        view.backgroundColor = .systemBackground

        web.isOpaque = false
        web.backgroundColor = .clear
        web.scrollView.backgroundColor = .clear
        web.scrollView.contentInsetAdjustmentBehavior = .automatic
        web.allowsBackForwardNavigationGestures = false
        web.navigationDelegate = self
        web.translatesAutoresizingMaskIntoConstraints = false
        if #available(iOS 16.4, *) { web.isInspectable = true }

        // Tabs
        let items: [(String, String, String, String)] = [
            ("sentences", "Read", "book", "book.fill"),
            ("stories", "Stories", "books.vertical", "books.vertical.fill"),
            ("tricky", "Practice", "star", "star.fill"),
        ]
        var navs: [UINavigationController] = []
        for (key, title, icon, iconOn) in items {
            let page = PageController(tab: key, title: title, shell: self)
            page.navigationItem.rightBarButtonItems = barItems()
            pages.append(page)
            let nav = UINavigationController(rootViewController: page)
            nav.navigationBar.prefersLargeTitles = false
            nav.tabBarItem = UITabBarItem(title: title, image: UIImage(systemName: icon), selectedImage: UIImage(systemName: iconOn))
            navs.append(nav)
        }
        viewControllers = navs

        // Bottom actions: Liquid Glass buttons above the tab bar
        actionModel.onTap = { [weak self] id in self?.js("LR.tap('\(id)')") }
        actionHost = UIHostingController(rootView: ActionBar(model: actionModel))
        actionHost.sizingOptions = .intrinsicContentSize
        actionHost.view.backgroundColor = .clear
        addChild(actionHost)
        view.addSubview(actionHost.view)
        actionHost.didMove(toParent: self)

        if let page = Bundle.main.url(forResource: "index", withExtension: "html", subdirectory: "www") {
            web.loadFileURL(page, allowingReadAccessTo: page.deletingLastPathComponent())
        }
    }

    override func viewDidLayoutSubviews() {
        super.viewDidLayoutSubviews()
        layoutActions()
    }

    /// Places the glass action buttons just above the floating tab bar.
    func layoutActions() {
        guard let host = actionHost, let nav = selectedViewController else { return }
        let w = view.bounds.width
        let size = host.sizeThatFits(in: CGSize(width: w, height: 300))
        var barTop = view.bounds.height - nav.view.safeAreaInsets.bottom
        if !tabBar.isHidden, tabBar.frame.minY > 0 { barTop = min(barTop, tabBar.frame.minY) }
        host.view.frame = CGRect(x: 0, y: barTop - size.height - 10, width: w, height: max(size.height, 1))
        view.bringSubviewToFront(host.view)
    }

    // MARK: Bar buttons

    private func barItems() -> [UIBarButtonItem] {
        let gear = UIBarButtonItem(image: UIImage(systemName: "gearshape"), primaryAction: UIAction { [weak self] _ in self?.openSettings() })
        gear.accessibilityLabel = "Settings"
        var cfg = UIButton.Configuration.plain()
        cfg.image = UIImage(systemName: "star.fill")?.withTintColor(.systemYellow, renderingMode: .alwaysOriginal)
        cfg.imagePadding = 5
        cfg.title = "0"
        cfg.baseForegroundColor = .label
        let b = UIButton(configuration: cfg)
        b.isUserInteractionEnabled = false
        b.tag = 77
        let starItem = UIBarButtonItem(customView: b)
        return [gear, .fixedSpace(0), starItem]
    }

    private func updateStars() {
        for p in pages {
            for item in p.navigationItem.rightBarButtonItems ?? [] {
                if let b = item.customView as? UIButton, b.tag == 77 {
                    var c = b.configuration
                    c?.title = "\(stars)"
                    b.configuration = c
                    b.accessibilityLabel = "\(stars) stars"
                }
            }
        }
    }

    // MARK: Web view placement

    func attachWeb(to page: PageController) {
        if web.superview !== page.view {
            web.removeFromSuperview()
            page.view.insertSubview(web, at: 0)
            NSLayoutConstraint.activate([
                web.topAnchor.constraint(equalTo: page.view.topAnchor),
                web.bottomAnchor.constraint(equalTo: page.view.bottomAnchor),
                web.leadingAnchor.constraint(equalTo: page.view.leadingAnchor),
                web.trailingAnchor.constraint(equalTo: page.view.trailingAnchor),
            ])
        }
        page.view.backgroundColor = pageColor
        page.setContentScrollView(web.scrollView, for: .top)
        page.setContentScrollView(web.scrollView, for: .bottom)
    }

    func tabBarController(_ tbc: UITabBarController, didSelect vc: UIViewController) {
        guard let i = viewControllers?.firstIndex(of: vc) else { return }
        let key = ShellController.tabs[i]
        if key == (lastUI["tab"] as? String), let back = lastUI["back"] as? [String: Any], let id = back["id"] as? String {
            js("LR.tap('\(id)')")          // tapping the current tab again goes back to its list
        } else {
            js("LR.tab('\(key)')")
        }
    }

    // MARK: Messages from the page

    func receive(_ body: Any) {
        guard let ui = body as? [String: Any], ui["t"] as? String == "ui" else { return }
        lastUI = ui

        if let dark = ui["dark"] as? Bool {
            let auto = ui["auto"] as? Bool ?? false      // Automatic theme follows the iPhone's Light/Dark setting
            let style: UIUserInterfaceStyle = auto ? .unspecified : (dark ? .dark : .light)
            if view.window?.overrideUserInterfaceStyle != style { view.window?.overrideUserInterfaceStyle = style }
        }
        if let hex = ui["bg"] as? String, let c = UIColor(hex: hex) {
            pageColor = c
            web.underPageBackgroundColor = c
            pages.forEach { $0.view.backgroundColor = c }
        }
        if let s = ui["stars"] as? Int, s != stars { stars = s; updateStars() }
        if let n = ui["badge"] as? Int, let navs = viewControllers, navs.count == 3 {
            navs[2].tabBarItem.badgeValue = n > 0 ? (n > 99 ? "99+" : "\(n)") : nil
        }

        let isStarted = ui["started"] as? Bool ?? false
        if isStarted != started { started = isStarted }
        setTabBarHidden(!started, animated: true)

        if let tab = ui["tab"] as? String, let i = ShellController.tabs.firstIndex(of: tab), i != selectedIndex {
            selectedIndex = i
        }
        let page = pages[selectedIndex]
        let detail = ui["detail"] as? String
        let title = (ui["title"] as? String) ?? page.title ?? ""
        let small = ui["small"] as? Bool ?? false     // the page's own large title has scrolled away
        page.navigationItem.title = detail ?? (small ? title : "")
        if let back = ui["back"] as? [String: Any], let id = back["id"] as? String {
            let item = UIBarButtonItem(image: UIImage(systemName: "chevron.backward"), primaryAction: UIAction { [weak self] _ in self?.js("LR.tap('\(id)')") })
            item.accessibilityLabel = back["label"] as? String ?? "Back"
            page.navigationItem.leftBarButtonItem = item
        } else {
            page.navigationItem.leftBarButtonItem = nil
        }

        let acts = (ui["actions"] as? [[String: Any]] ?? []).compactMap { d -> WebAction? in
            guard let id = d["id"] as? String else { return nil }
            return WebAction(id: id, label: d["label"] as? String ?? "", icon: d["icon"] as? String ?? "", kind: d["kind"] as? String ?? "g")
        }
        if acts != actionModel.actions {
            actionModel.actions = acts
            DispatchQueue.main.async { self.layoutActions() }
        }
        let extra: CGFloat = acts.isEmpty ? 0 : 74
        pages.forEach { if $0.additionalSafeAreaInsets.bottom != extra { $0.additionalSafeAreaInsets.bottom = extra } }
    }

    func webView(_ webView: WKWebView, didFinish navigation: WKNavigation!) {
        js("LR.start()")
    }

    func webView(_ webView: WKWebView, decidePolicyFor action: WKNavigationAction,
                 decisionHandler: @escaping (WKNavigationActionPolicy) -> Void) {
        if let url = action.request.url, !url.isFileURL, url.scheme != "about", url.scheme != "data" {
            UIApplication.shared.open(url)
            decisionHandler(.cancel)
            return
        }
        decisionHandler(.allow)
    }

    func webViewWebContentProcessDidTerminate(_ webView: WKWebView) { webView.reload() }

    // MARK: Talking to the page

    func js(_ code: String) { web.evaluateJavaScript(code, completionHandler: nil) }

    func jsAsync(_ code: String, args: [String: Any] = [:], done: @escaping (Any?) -> Void) {
        web.callAsyncJavaScript(code, arguments: args, in: nil, in: .page) { result in
            switch result {
            case .success(let v): done(v)
            case .failure: done(nil)
            }
        }
    }

    // MARK: Settings (with the grown-up lock)

    func setActionsVisible(_ on: Bool) {
        UIView.animate(withDuration: 0.2) { self.actionHost.view.alpha = on ? 1 : 0 }
    }

    func openSettings() {
        setActionsVisible(false)
        web.evaluateJavaScript("LR.settings()") { [weak self] value, _ in
            guard let self, let s = value as? String, let data = s.data(using: .utf8),
                  let obj = try? JSONSerialization.jsonObject(with: data) as? [String: Any] else { return }
            self.lockOn = obj["lock"] as? Bool ?? true
            if self.lockOn {
                let gate = UIHostingController(rootView: GateView(onOpen: { [weak self] in
                    self?.dismiss(animated: true) { self?.presentSettings(obj) }
                }, onCancel: { [weak self] in self?.dismiss(animated: true) })
                    .onDisappear { [weak self] in self?.setActionsVisible(true) })
                if let sheet = gate.sheetPresentationController {
                    sheet.detents = [.custom { _ in 270 }]
                    sheet.prefersGrabberVisible = false
                }
                self.present(gate, animated: true)
            } else {
                self.presentSettings(obj)
            }
        }
    }

    private func presentSettings(_ obj: [String: Any]) {
        let model = SettingsModel(shell: self, data: obj)
        setActionsVisible(false)
        let host = UIHostingController(rootView: SettingsView(model: model).onDisappear { [weak self] in self?.setActionsVisible(true) })
        if let sheet = host.sheetPresentationController {
            sheet.detents = [.medium(), .large()]
            sheet.selectedDetentIdentifier = .large
            sheet.prefersGrabberVisible = true
            sheet.largestUndimmedDetentIdentifier = .medium     // the page stays bright so look changes are visible
        }
        present(host, animated: true)
    }
}

extension UIColor {
    convenience init?(hex: String) {
        var h = hex.trimmingCharacters(in: .whitespaces)
        if h.hasPrefix("#") { h.removeFirst() }
        guard h.count == 6, let v = UInt32(h, radix: 16) else { return nil }
        self.init(red: CGFloat((v >> 16) & 0xff) / 255, green: CGFloat((v >> 8) & 0xff) / 255, blue: CGFloat(v & 0xff) / 255, alpha: 1)
    }
    var hexString: String {
        var r: CGFloat = 0, g: CGFloat = 0, b: CGFloat = 0, a: CGFloat = 0
        getRed(&r, green: &g, blue: &b, alpha: &a)
        let c = { (x: CGFloat) in max(0, min(255, Int((x * 255).rounded()))) }
        return String(format: "#%02x%02x%02x", c(r), c(g), c(b))
    }
}
