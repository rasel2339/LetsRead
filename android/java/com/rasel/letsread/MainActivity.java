package com.rasel.letsread;

import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;
import android.view.Window;
import android.webkit.ValueCallback;
import android.webkit.WebSettings;
import android.webkit.WebView;

/** The whole app is a web page in a WebView. This activity also finishes in-app updates. */
public class MainActivity extends Activity {
    static final String INSTALL_ACTION = "com.rasel.letsread.INSTALL";
    private WebView web;

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        Window w = getWindow();
        int navy = 0xff161a2e;
        w.setStatusBarColor(navy);
        w.setNavigationBarColor(navy);
        web = new WebView(this);
        web.setBackgroundColor(navy);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setAllowFileAccess(true);
        s.setAllowFileAccessFromFileURLs(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        web.setWebViewClient(new LinkClient(this));
        web.addJavascriptInterface(new Updater(this), "AndroidApp");
        setContentView(web);
        web.loadUrl("file:///android_asset/www/index.html");
        handleInstallResult(getIntent());   // in case Android restarted the app to show the install screen
    }

    @Override
    protected void onNewIntent(Intent intent) {
        super.onNewIntent(intent);
        handleInstallResult(intent);
    }

    /** Android reports back here while installing an update. */
    void handleInstallResult(Intent intent) {
        if (intent == null || !INSTALL_ACTION.equals(intent.getAction())) return;
        int status = intent.getIntExtra("android.content.pm.extra.STATUS", -999);
        if (status == -1) {                       // STATUS_PENDING_USER_ACTION: show Android's "Install?" screen
            Intent confirm = (Intent) intent.getParcelableExtra("android.intent.extra.INTENT");
            if (confirm != null) {
                try { startActivity(confirm); } catch (Exception e) { js("LRUpdate.status('failed'," + Updater.quote(e.toString()) + ")"); return; }
            }
            js("LRUpdate.status('confirm')");
        } else if (status == 0) {                 // STATUS_SUCCESS (normally the app restarts before this arrives)
            js("LRUpdate.status('done')");
        } else if (status == 3) {                 // STATUS_FAILURE_ABORTED: the person tapped Cancel
            js("LRUpdate.status('cancelled')");
        } else {
            String msg = intent.getStringExtra("android.content.pm.extra.STATUS_MESSAGE");
            js("LRUpdate.status('failed'," + Updater.quote(msg == null ? ("code " + status) : msg) + ")");
        }
    }

    void js(final String code) {
        runOnUiThread(new Runnable() {
            public void run() { if (web != null) web.evaluateJavascript("window.LRUpdate&&" + code, null); }
        });
    }

    /** Back goes to the previous screen in the app; only on the first screen does it leave the app. */
    @Override
    public void onBackPressed() {
        if (web == null) { super.onBackPressed(); return; }
        web.evaluateJavascript("(window.LR&&LR.back)?String(LR.back()):'false'", new ValueCallback<String>() {
            public void onReceiveValue(String handled) {
                if (!"\"true\"".equals(handled)) MainActivity.super.onBackPressed();
            }
        });
    }

    @Override
    protected void onPause() { super.onPause(); if (web != null) web.onPause(); }

    @Override
    protected void onResume() { super.onResume(); if (web != null) web.onResume(); }
}
