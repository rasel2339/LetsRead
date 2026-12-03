.class Lcom/rasel/letsread/MainActivity$1;
.super Ljava/lang/Object;
.implements Ljava/lang/Runnable;
.source "MainActivity.java"

.annotation system Ldalvik/annotation/EnclosingMethod;
  value = Lcom/rasel/letsread/MainActivity;->js(Ljava/lang/String;)V
.end annotation
.annotation system Ldalvik/annotation/InnerClass;
  accessFlags = 0
  name = null
.end annotation

.field final synthetic this$0:Lcom/rasel/letsread/MainActivity;

.field final synthetic val$code:Ljava/lang/String;

.method constructor <init>(Lcom/rasel/letsread/MainActivity;Ljava/lang/String;)V
  .annotation system Ldalvik/annotation/Signature;
    value = {
      "()V"
    }
  .end annotation
  .registers 3
  .prologue
  .line 64
    iput-object p1, p0, Lcom/rasel/letsread/MainActivity$1;->this$0:Lcom/rasel/letsread/MainActivity;
    iput-object p2, p0, Lcom/rasel/letsread/MainActivity$1;->val$code:Ljava/lang/String;
    invoke-direct { p0 }, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public run()V
  .registers 4
  .prologue
  .line 65
    iget-object v0, p0, Lcom/rasel/letsread/MainActivity$1;->this$0:Lcom/rasel/letsread/MainActivity;
    invoke-static { v0 }, Lcom/rasel/letsread/MainActivity;->access$000(Lcom/rasel/letsread/MainActivity;)Landroid/webkit/WebView;
    move-result-object v0
    if-eqz v0, :L0
    iget-object v0, p0, Lcom/rasel/letsread/MainActivity$1;->this$0:Lcom/rasel/letsread/MainActivity;
    invoke-static { v0 }, Lcom/rasel/letsread/MainActivity;->access$000(Lcom/rasel/letsread/MainActivity;)Landroid/webkit/WebView;
    move-result-object v0
    new-instance v1, Ljava/lang/StringBuilder;
    invoke-direct { v1 }, Ljava/lang/StringBuilder;-><init>()V
    const-string v2, "window.LRUpdate&&"
    invoke-virtual { v1, v2 }, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v1
    iget-object v2, p0, Lcom/rasel/letsread/MainActivity$1;->val$code:Ljava/lang/String;
    invoke-virtual { v1, v2 }, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v1
    invoke-virtual { v1 }, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v1
    const/4 v2, 0
    invoke-virtual { v0, v1, v2 }, Landroid/webkit/WebView;->evaluateJavascript(Ljava/lang/String;Landroid/webkit/ValueCallback;)V
  :L0
    return-void
.end method
