package com.rasel.letsread;

import android.app.PendingIntent;
import android.content.Intent;
import android.content.pm.PackageInstaller;
import android.webkit.JavascriptInterface;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;

/**
 * Downloads a new APK inside the app and hands it to Android's installer.
 * The page calls AndroidApp.install(url); progress comes back through window.LRUpdate.
 */
public class Updater {
    private final MainActivity act;
    private volatile boolean busy;

    Updater(MainActivity act) { this.act = act; }

    @JavascriptInterface
    public int version() { return 2; }   // version of this bridge

    @JavascriptInterface
    public void install(final String url) {
        if (busy) return;
        busy = true;
        new Thread(new Runnable() { public void run() { download(url); } }).start();
    }

    private void download(String url) {
        PackageInstaller.Session session = null;
        try {
            PackageInstaller pi = act.getPackageManager().getPackageInstaller();
            int id = pi.createSession(new PackageInstaller.SessionParams(1));   // MODE_FULL_INSTALL
            session = pi.openSession(id);

            HttpURLConnection c = (HttpURLConnection) new URL(url).openConnection();
            c.setInstanceFollowRedirects(true);
            c.setConnectTimeout(20000);
            c.setReadTimeout(30000);
            int total = c.getContentLength();
            InputStream in = c.getInputStream();
            OutputStream out = session.openWrite("LetsRead.apk", 0, total > 0 ? total : -1);
            byte[] buf = new byte[65536];
            long done = 0;
            int n, last = -1;
            while ((n = in.read(buf)) > 0) {
                out.write(buf, 0, n);
                done += n;
                if (total > 0) {
                    int pct = (int) (done * 100 / total);
                    if (pct != last) { last = pct; act.js("LRUpdate.progress(" + pct + ")"); }
                }
            }
            session.fsync(out);
            out.close();
            in.close();

            Intent back = new Intent(act, MainActivity.class);
            back.setAction(MainActivity.INSTALL_ACTION);
            // FLAG_UPDATE_CURRENT | FLAG_MUTABLE (Android fills in the result)
            PendingIntent pending = PendingIntent.getActivity(act, 7, back, 0x08000000 | 0x02000000);
            act.js("LRUpdate.status('installing')");
            session.commit(pending.getIntentSender());
            session.close();
        } catch (Exception e) {
            if (session != null) { try { session.abandon(); } catch (Exception ignored) {} }
            act.js("LRUpdate.status('failed'," + quote(e.toString()) + ")");
        } finally {
            busy = false;
        }
    }

    static String quote(String s) {
        StringBuilder b = new StringBuilder("\"");
        for (char ch : s.toCharArray()) {
            if (ch == '"' || ch == '\\') b.append('\\').append(ch);
            else if (ch < 32) b.append(' ');
            else b.append(ch);
        }
        return b.append('"').toString();
    }
}
