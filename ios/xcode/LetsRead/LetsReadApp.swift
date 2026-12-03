import SwiftUI
import AVFoundation

@main
struct LetsReadApp: App {
    init() {
        // Play the reading voice even when the Silent switch is on.
        let s = AVAudioSession.sharedInstance()
        try? s.setCategory(.playback, mode: .spokenAudio, options: [])
        try? s.setActive(true)
    }

    var body: some Scene {
        WindowGroup {
            if #available(iOS 26.0, *) {
                NativeShell().ignoresSafeArea()          // system tab bar, navigation bars and Liquid Glass
            } else {
                ReaderView().ignoresSafeArea()           // older iPhones: the web app draws its own bars
                    .background(Color.black)
            }
        }
    }
}
