.class Lcom/rasel/letsread/MainActivity$2;
.super Ljava/lang/Object;
.implements Landroid/webkit/ValueCallback;
.source "MainActivity.java"

.annotation system Ldalvik/annotation/EnclosingMethod;
  value = Lcom/rasel/letsread/MainActivity;->onBackPressed()V
.end annotation
.annotation system Ldalvik/annotation/InnerClass;
  accessFlags = 0
  name = null
.end annotation
.annotation system Ldalvik/annotation/Signature;
  value = {
    "Ljava/lang/Object;",
    "Landroid/webkit/ValueCallback",
    "<",
    "Ljava/lang/String;",
    ">;"
  }
.end annotation

.field final synthetic this$0:Lcom/rasel/letsread/MainActivity;

.method constructor <init>(Lcom/rasel/letsread/MainActivity;)V
  .registers 2
  .prologue
  .line 74
    iput-object p1, p0, Lcom/rasel/letsread/MainActivity$2;->this$0:Lcom/rasel/letsread/MainActivity;
    invoke-direct { p0 }, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public bridge synthetic onReceiveValue(Ljava/lang/Object;)V
  .registers 2
  .prologue
  .line 74
    check-cast p1, Ljava/lang/String;
    invoke-virtual { p0, p1 }, Lcom/rasel/letsread/MainActivity$2;->onReceiveValue(Ljava/lang/String;)V
    return-void
.end method

.method public onReceiveValue(Ljava/lang/String;)V
  .registers 3
  .prologue
  .line 76
    const-string v0, "\"true\""
    invoke-virtual { v0, p1 }, Ljava/lang/String;->equals(Ljava/lang/Object;)Z
    move-result v0
    if-nez v0, :L0
    iget-object v0, p0, Lcom/rasel/letsread/MainActivity$2;->this$0:Lcom/rasel/letsread/MainActivity;
    invoke-static { v0 }, Lcom/rasel/letsread/MainActivity;->access$101(Lcom/rasel/letsread/MainActivity;)V
  :L0
  .line 77
    return-void
.end method
