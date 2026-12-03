.class Lcom/rasel/letsread/Updater$1;
.super Ljava/lang/Object;
.implements Ljava/lang/Runnable;
.source "Updater.java"

.annotation system Ldalvik/annotation/EnclosingMethod;
  value = Lcom/rasel/letsread/Updater;->install(Ljava/lang/String;)V
.end annotation
.annotation system Ldalvik/annotation/InnerClass;
  accessFlags = 0
  name = null
.end annotation

.field final synthetic this$0:Lcom/rasel/letsread/Updater;

.field final synthetic val$url:Ljava/lang/String;

.method constructor <init>(Lcom/rasel/letsread/Updater;Ljava/lang/String;)V
  .annotation system Ldalvik/annotation/Signature;
    value = {
      "()V"
    }
  .end annotation
  .registers 3
  .prologue
  .line 29
    iput-object p1, p0, Lcom/rasel/letsread/Updater$1;->this$0:Lcom/rasel/letsread/Updater;
    iput-object p2, p0, Lcom/rasel/letsread/Updater$1;->val$url:Ljava/lang/String;
    invoke-direct { p0 }, Ljava/lang/Object;-><init>()V
    return-void
.end method

.method public run()V
  .registers 3
  .prologue
  .line 29
    iget-object v0, p0, Lcom/rasel/letsread/Updater$1;->this$0:Lcom/rasel/letsread/Updater;
    iget-object v1, p0, Lcom/rasel/letsread/Updater$1;->val$url:Ljava/lang/String;
    invoke-static { v0, v1 }, Lcom/rasel/letsread/Updater;->access$000(Lcom/rasel/letsread/Updater;Ljava/lang/String;)V
    return-void
.end method
