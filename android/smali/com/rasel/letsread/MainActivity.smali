.class public Lcom/rasel/letsread/MainActivity;
.super Landroid/app/Activity;
.source "MainActivity.java"

.field final static INSTALL_ACTION:Ljava/lang/String; = "com.rasel.letsread.INSTALL"

.field private web:Landroid/webkit/WebView;

.method public constructor <init>()V
  .registers 1
  .prologue
  .line 12
    invoke-direct { p0 }, Landroid/app/Activity;-><init>()V
    return-void
.end method

.method static synthetic access$000(Lcom/rasel/letsread/MainActivity;)Landroid/webkit/WebView;
  .registers 2
  .prologue
  .line 12
    iget-object v0, p0, Lcom/rasel/letsread/MainActivity;->web:Landroid/webkit/WebView;
    return-object v0
.end method

.method static synthetic access$101(Lcom/rasel/letsread/MainActivity;)V
  .registers 1
  .prologue
  .line 12
    invoke-super { p0 }, Landroid/app/Activity;->onBackPressed()V
    return-void
.end method

.method handleInstallResult(Landroid/content/Intent;)V
  .catch Ljava/lang/Exception; { :L2 .. :L3 } :L4
  .registers 6
  .prologue
  .line 46
    if-eqz p1, :L0
    const-string v0, "com.rasel.letsread.INSTALL"
    invoke-virtual { p1 }, Landroid/content/Intent;->getAction()Ljava/lang/String;
    move-result-object v1
    invoke-virtual { v0, v1 }, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v0
    if-nez v0, :L1
  :L0
  .line 62
    return-void
  :L1
  .line 47
    const-string v0, "android.content.pm.extra.STATUS"
    const/16 v1, -999
    invoke-virtual { p1, v0, v1 }, Landroid/content/Intent;->getIntExtra(Ljava/lang/String;I)I
    move-result v1
  .line 48
    const/4 v0, -1
    if-ne v1, v0, :L5
  .line 49
    const-string v0, "android.intent.extra.INTENT"
    invoke-virtual { p1, v0 }, Landroid/content/Intent;->getParcelableExtra(Ljava/lang/String;)Landroid/os/Parcelable;
    move-result-object v0
    check-cast v0, Landroid/content/Intent;
  .line 50
    if-eqz v0, :L3
  :L2
  .line 51
    invoke-virtual { p0, v0 }, Lcom/rasel/letsread/MainActivity;->startActivity(Landroid/content/Intent;)V
  :L3
  .line 53
    const-string v0, "LRUpdate.status('confirm')"
    invoke-virtual { p0, v0 }, Lcom/rasel/letsread/MainActivity;->js(Ljava/lang/String;)V
    goto :L0
  :L4
  .line 51
    move-exception v0
    new-instance v1, Ljava/lang/StringBuilder;
    invoke-direct { v1 }, Ljava/lang/StringBuilder;-><init>()V
    const-string v2, "LRUpdate.status('failed',"
    invoke-virtual { v1, v2 }, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v1
    invoke-virtual { v0 }, Ljava/lang/Exception;->toString()Ljava/lang/String;
    move-result-object v0
    invoke-static { v0 }, Lcom/rasel/letsread/Updater;->quote(Ljava/lang/String;)Ljava/lang/String;
    move-result-object v0
    invoke-virtual { v1, v0 }, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v0
    const-string v1, ")"
    invoke-virtual { v0, v1 }, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v0
    invoke-virtual { v0 }, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v0
    invoke-virtual { p0, v0 }, Lcom/rasel/letsread/MainActivity;->js(Ljava/lang/String;)V
    goto :L0
  :L5
  .line 54
    if-nez v1, :L6
  .line 55
    const-string v0, "LRUpdate.status('done')"
    invoke-virtual { p0, v0 }, Lcom/rasel/letsread/MainActivity;->js(Ljava/lang/String;)V
    goto :L0
  :L6
  .line 56
    const/4 v0, 3
    if-ne v1, v0, :L7
  .line 57
    const-string v0, "LRUpdate.status('cancelled')"
    invoke-virtual { p0, v0 }, Lcom/rasel/letsread/MainActivity;->js(Ljava/lang/String;)V
    goto :L0
  :L7
  .line 59
    const-string v0, "android.content.pm.extra.STATUS_MESSAGE"
    invoke-virtual { p1, v0 }, Landroid/content/Intent;->getStringExtra(Ljava/lang/String;)Ljava/lang/String;
    move-result-object v0
  .line 60
    new-instance v2, Ljava/lang/StringBuilder;
    invoke-direct { v2 }, Ljava/lang/StringBuilder;-><init>()V
    const-string v3, "LRUpdate.status('failed',"
    invoke-virtual { v2, v3 }, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v2
    if-nez v0, :L8
    new-instance v0, Ljava/lang/StringBuilder;
    invoke-direct { v0 }, Ljava/lang/StringBuilder;-><init>()V
    const-string v3, "code "
    invoke-virtual { v0, v3 }, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v0
    invoke-virtual { v0, v1 }, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;
    move-result-object v0
    invoke-virtual { v0 }, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v0
  :L8
    invoke-static { v0 }, Lcom/rasel/letsread/Updater;->quote(Ljava/lang/String;)Ljava/lang/String;
    move-result-object v0
    invoke-virtual { v2, v0 }, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v0
    const-string v1, ")"
    invoke-virtual { v0, v1 }, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v0
    invoke-virtual { v0 }, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v0
    invoke-virtual { p0, v0 }, Lcom/rasel/letsread/MainActivity;->js(Ljava/lang/String;)V
    goto/16 :L0
.end method

.method js(Ljava/lang/String;)V
  .registers 3
  .prologue
  .line 65
    new-instance v0, Lcom/rasel/letsread/MainActivity$1;
    invoke-direct { v0, p0, p1 }, Lcom/rasel/letsread/MainActivity$1;-><init>(Lcom/rasel/letsread/MainActivity;Ljava/lang/String;)V
    invoke-virtual { p0, v0 }, Lcom/rasel/letsread/MainActivity;->runOnUiThread(Ljava/lang/Runnable;)V
  .line 68
    return-void
.end method

.method public onBackPressed()V
  .registers 4
  .prologue
  .line 73
    iget-object v0, p0, Lcom/rasel/letsread/MainActivity;->web:Landroid/webkit/WebView;
    if-nez v0, :L1
    invoke-super { p0 }, Landroid/app/Activity;->onBackPressed()V
  :L0
  .line 79
    return-void
  :L1
  .line 74
    iget-object v0, p0, Lcom/rasel/letsread/MainActivity;->web:Landroid/webkit/WebView;
    const-string v1, "(window.LR&&LR.back)?String(LR.back()):'false'"
    new-instance v2, Lcom/rasel/letsread/MainActivity$2;
    invoke-direct { v2, p0 }, Lcom/rasel/letsread/MainActivity$2;-><init>(Lcom/rasel/letsread/MainActivity;)V
    invoke-virtual { v0, v1, v2 }, Landroid/webkit/WebView;->evaluateJavascript(Ljava/lang/String;Landroid/webkit/ValueCallback;)V
    goto :L0
.end method

.method protected onCreate(Landroid/os/Bundle;)V
  .registers 5
  .prologue
    const/4 v2, 1
  .line 18
    invoke-super { p0, p1 }, Landroid/app/Activity;->onCreate(Landroid/os/Bundle;)V
  .line 19
    invoke-virtual { p0 }, Lcom/rasel/letsread/MainActivity;->getWindow()Landroid/view/Window;
    move-result-object v0
  .line 20
    const v1, -15328722
  .line 21
    invoke-virtual { v0, v1 }, Landroid/view/Window;->setStatusBarColor(I)V
  .line 22
    invoke-virtual { v0, v1 }, Landroid/view/Window;->setNavigationBarColor(I)V
  .line 23
    new-instance v0, Landroid/webkit/WebView;
    invoke-direct { v0, p0 }, Landroid/webkit/WebView;-><init>(Landroid/content/Context;)V
    iput-object v0, p0, Lcom/rasel/letsread/MainActivity;->web:Landroid/webkit/WebView;
  .line 24
    iget-object v0, p0, Lcom/rasel/letsread/MainActivity;->web:Landroid/webkit/WebView;
    invoke-virtual { v0, v1 }, Landroid/webkit/WebView;->setBackgroundColor(I)V
  .line 25
    iget-object v0, p0, Lcom/rasel/letsread/MainActivity;->web:Landroid/webkit/WebView;
    invoke-virtual { v0 }, Landroid/webkit/WebView;->getSettings()Landroid/webkit/WebSettings;
    move-result-object v0
  .line 26
    invoke-virtual { v0, v2 }, Landroid/webkit/WebSettings;->setJavaScriptEnabled(Z)V
  .line 27
    invoke-virtual { v0, v2 }, Landroid/webkit/WebSettings;->setDomStorageEnabled(Z)V
  .line 28
    invoke-virtual { v0, v2 }, Landroid/webkit/WebSettings;->setAllowFileAccess(Z)V
  .line 29
    invoke-virtual { v0, v2 }, Landroid/webkit/WebSettings;->setAllowFileAccessFromFileURLs(Z)V
  .line 30
    const/4 v1, 0
    invoke-virtual { v0, v1 }, Landroid/webkit/WebSettings;->setMediaPlaybackRequiresUserGesture(Z)V
  .line 31
    iget-object v0, p0, Lcom/rasel/letsread/MainActivity;->web:Landroid/webkit/WebView;
    new-instance v1, Lcom/rasel/letsread/LinkClient;
    invoke-direct { v1, p0 }, Lcom/rasel/letsread/LinkClient;-><init>(Landroid/app/Activity;)V
    invoke-virtual { v0, v1 }, Landroid/webkit/WebView;->setWebViewClient(Landroid/webkit/WebViewClient;)V
  .line 32
    iget-object v0, p0, Lcom/rasel/letsread/MainActivity;->web:Landroid/webkit/WebView;
    new-instance v1, Lcom/rasel/letsread/Updater;
    invoke-direct { v1, p0 }, Lcom/rasel/letsread/Updater;-><init>(Lcom/rasel/letsread/MainActivity;)V
    const-string v2, "AndroidApp"
    invoke-virtual { v0, v1, v2 }, Landroid/webkit/WebView;->addJavascriptInterface(Ljava/lang/Object;Ljava/lang/String;)V
  .line 33
    iget-object v0, p0, Lcom/rasel/letsread/MainActivity;->web:Landroid/webkit/WebView;
    invoke-virtual { p0, v0 }, Lcom/rasel/letsread/MainActivity;->setContentView(Landroid/view/View;)V
  .line 34
    iget-object v0, p0, Lcom/rasel/letsread/MainActivity;->web:Landroid/webkit/WebView;
    const-string v1, "file:///android_asset/www/index.html"
    invoke-virtual { v0, v1 }, Landroid/webkit/WebView;->loadUrl(Ljava/lang/String;)V
  .line 35
    invoke-virtual { p0 }, Lcom/rasel/letsread/MainActivity;->getIntent()Landroid/content/Intent;
    move-result-object v0
    invoke-virtual { p0, v0 }, Lcom/rasel/letsread/MainActivity;->handleInstallResult(Landroid/content/Intent;)V
  .line 36
    return-void
.end method

.method protected onNewIntent(Landroid/content/Intent;)V
  .registers 2
  .prologue
  .line 40
    invoke-super { p0, p1 }, Landroid/app/Activity;->onNewIntent(Landroid/content/Intent;)V
  .line 41
    invoke-virtual { p0, p1 }, Lcom/rasel/letsread/MainActivity;->handleInstallResult(Landroid/content/Intent;)V
  .line 42
    return-void
.end method

.method protected onPause()V
  .registers 2
  .prologue
  .line 82
    invoke-super { p0 }, Landroid/app/Activity;->onPause()V
    iget-object v0, p0, Lcom/rasel/letsread/MainActivity;->web:Landroid/webkit/WebView;
    if-eqz v0, :L0
    iget-object v0, p0, Lcom/rasel/letsread/MainActivity;->web:Landroid/webkit/WebView;
    invoke-virtual { v0 }, Landroid/webkit/WebView;->onPause()V
  :L0
    return-void
.end method

.method protected onResume()V
  .registers 2
  .prologue
  .line 85
    invoke-super { p0 }, Landroid/app/Activity;->onResume()V
    iget-object v0, p0, Lcom/rasel/letsread/MainActivity;->web:Landroid/webkit/WebView;
    if-eqz v0, :L0
    iget-object v0, p0, Lcom/rasel/letsread/MainActivity;->web:Landroid/webkit/WebView;
    invoke-virtual { v0 }, Landroid/webkit/WebView;->onResume()V
  :L0
    return-void
.end method
