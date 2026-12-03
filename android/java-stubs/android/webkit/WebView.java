package android.webkit; public class WebView extends android.widget.AbsoluteLayout {
 public WebView(android.content.Context c){} public WebSettings getSettings(){return null;} public void setWebViewClient(WebViewClient c){}
 public void loadUrl(String u){} public void onPause(){} public void onResume(){} public void addJavascriptInterface(Object o,String n){}
 public void evaluateJavascript(String s, ValueCallback<String> cb){} public boolean canGoBack(){return false;} }
