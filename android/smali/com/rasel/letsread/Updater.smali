.class public Lcom/rasel/letsread/Updater;
.super Ljava/lang/Object;
.source "Updater.java"

.field private final act:Lcom/rasel/letsread/MainActivity;

.field private volatile busy:Z

.method constructor <init>(Lcom/rasel/letsread/MainActivity;)V
  .registers 2
  .prologue
  .line 20
    invoke-direct { p0 }, Ljava/lang/Object;-><init>()V
    iput-object p1, p0, Lcom/rasel/letsread/Updater;->act:Lcom/rasel/letsread/MainActivity;
    return-void
.end method

.method static synthetic access$000(Lcom/rasel/letsread/Updater;Ljava/lang/String;)V
  .registers 2
  .prologue
  .line 16
    invoke-direct { p0, p1 }, Lcom/rasel/letsread/Updater;->download(Ljava/lang/String;)V
    return-void
.end method

.method private download(Ljava/lang/String;)V
  .catch Ljava/lang/Exception; { :L0 .. :L1 } :L10
  .catchall { :L0 .. :L1 } :L15
  .catch Ljava/lang/Exception; { :L2 .. :L8 } :L17
  .catchall { :L2 .. :L8 } :L15
  .catch Ljava/lang/Exception; { :L12 .. :L13 } :L16
  .catchall { :L12 .. :L13 } :L15
  .catchall { :L13 .. :L14 } :L15
  .registers 16
  .prologue
    const-wide/16 v6, 0
    const/4 v11, 0
  .line 33
    const/4 v2, 0
  :L0
  .line 35
    iget-object v0, p0, Lcom/rasel/letsread/Updater;->act:Lcom/rasel/letsread/MainActivity;
    invoke-virtual { v0 }, Lcom/rasel/letsread/MainActivity;->getPackageManager()Landroid/content/pm/PackageManager;
    move-result-object v0
    invoke-virtual { v0 }, Landroid/content/pm/PackageManager;->getPackageInstaller()Landroid/content/pm/PackageInstaller;
    move-result-object v0
  .line 36
    new-instance v1, Landroid/content/pm/PackageInstaller$SessionParams;
    const/4 v3, 1
    invoke-direct { v1, v3 }, Landroid/content/pm/PackageInstaller$SessionParams;-><init>(I)V
    invoke-virtual { v0, v1 }, Landroid/content/pm/PackageInstaller;->createSession(Landroid/content/pm/PackageInstaller$SessionParams;)I
    move-result v1
  .line 37
    invoke-virtual { v0, v1 }, Landroid/content/pm/PackageInstaller;->openSession(I)Landroid/content/pm/PackageInstaller$Session;
  :L1
    move-result-object v0
  :L2
  .line 39
    new-instance v1, Ljava/net/URL;
    invoke-direct { v1, p1 }, Ljava/net/URL;-><init>(Ljava/lang/String;)V
    invoke-virtual { v1 }, Ljava/net/URL;->openConnection()Ljava/net/URLConnection;
    move-result-object v1
    check-cast v1, Ljava/net/HttpURLConnection;
  .line 40
    const/4 v2, 1
    invoke-virtual { v1, v2 }, Ljava/net/HttpURLConnection;->setInstanceFollowRedirects(Z)V
  .line 41
    const/16 v2, 20000
    invoke-virtual { v1, v2 }, Ljava/net/HttpURLConnection;->setConnectTimeout(I)V
  .line 42
    const/16 v2, 30000
    invoke-virtual { v1, v2 }, Ljava/net/HttpURLConnection;->setReadTimeout(I)V
  .line 43
    invoke-virtual { v1 }, Ljava/net/HttpURLConnection;->getContentLength()I
    move-result v8
  .line 44
    invoke-virtual { v1 }, Ljava/net/HttpURLConnection;->getInputStream()Ljava/io/InputStream;
    move-result-object v9
  .line 45
    const-string v1, "LetsRead.apk"
    const-wide/16 v2, 0
    if-lez v8, :L6
    int-to-long v4, v8
  :L3
    invoke-virtual/range { v0 .. v5 }, Landroid/content/pm/PackageInstaller$Session;->openWrite(Ljava/lang/String;JJ)Ljava/io/OutputStream;
    move-result-object v3
  .line 46
    const v1, 0x10000
    new-array v10, v1, [B
  .line 48
    const/4 v2, -1
    move-wide v4, v6
  :L4
  .line 49
    invoke-virtual { v9, v10 }, Ljava/io/InputStream;->read([B)I
    move-result v1
    if-lez v1, :L7
  .line 50
    const/4 v6, 0
    invoke-virtual { v3, v10, v6, v1 }, Ljava/io/OutputStream;->write([BII)V
  .line 51
    int-to-long v6, v1
    add-long/2addr v4, v6
  .line 52
    if-lez v8, :L4
  .line 53
    const-wide/16 v6, 100
    mul-long/2addr v6, v4
    int-to-long v12, v8
    div-long/2addr v6, v12
    long-to-int v1, v6
  .line 54
    if-eq v1, v2, :L18
    iget-object v2, p0, Lcom/rasel/letsread/Updater;->act:Lcom/rasel/letsread/MainActivity;
    new-instance v6, Ljava/lang/StringBuilder;
    invoke-direct { v6 }, Ljava/lang/StringBuilder;-><init>()V
    const-string v7, "LRUpdate.progress("
    invoke-virtual { v6, v7 }, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v6
    invoke-virtual { v6, v1 }, Ljava/lang/StringBuilder;->append(I)Ljava/lang/StringBuilder;
    move-result-object v6
    const-string v7, ")"
    invoke-virtual { v6, v7 }, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v6
    invoke-virtual { v6 }, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v6
    invoke-virtual { v2, v6 }, Lcom/rasel/letsread/MainActivity;->js(Ljava/lang/String;)V
  :L5
    move v2, v1
  .line 55
    goto :L4
  :L6
  .line 45
    const-wide/16 v4, -1
    goto :L3
  :L7
  .line 57
    invoke-virtual { v0, v3 }, Landroid/content/pm/PackageInstaller$Session;->fsync(Ljava/io/OutputStream;)V
  .line 58
    invoke-virtual { v3 }, Ljava/io/OutputStream;->close()V
  .line 59
    invoke-virtual { v9 }, Ljava/io/InputStream;->close()V
  .line 61
    new-instance v1, Landroid/content/Intent;
    iget-object v2, p0, Lcom/rasel/letsread/Updater;->act:Lcom/rasel/letsread/MainActivity;
    const-class v3, Lcom/rasel/letsread/MainActivity;
    invoke-direct { v1, v2, v3 }, Landroid/content/Intent;-><init>(Landroid/content/Context;Ljava/lang/Class;)V
  .line 62
    const-string v2, "com.rasel.letsread.INSTALL"
    invoke-virtual { v1, v2 }, Landroid/content/Intent;->setAction(Ljava/lang/String;)Landroid/content/Intent;
  .line 64
    iget-object v2, p0, Lcom/rasel/letsread/Updater;->act:Lcom/rasel/letsread/MainActivity;
    const/4 v3, 7
    const v4, 0xa000000
    invoke-static { v2, v3, v1, v4 }, Landroid/app/PendingIntent;->getActivity(Landroid/content/Context;ILandroid/content/Intent;I)Landroid/app/PendingIntent;
    move-result-object v1
  .line 65
    iget-object v2, p0, Lcom/rasel/letsread/Updater;->act:Lcom/rasel/letsread/MainActivity;
    const-string v3, "LRUpdate.status('installing')"
    invoke-virtual { v2, v3 }, Lcom/rasel/letsread/MainActivity;->js(Ljava/lang/String;)V
  .line 66
    invoke-virtual { v1 }, Landroid/app/PendingIntent;->getIntentSender()Landroid/content/IntentSender;
    move-result-object v1
    invoke-virtual { v0, v1 }, Landroid/content/pm/PackageInstaller$Session;->commit(Landroid/content/IntentSender;)V
  .line 67
    invoke-virtual { v0 }, Landroid/content/pm/PackageInstaller$Session;->close()V
  :L8
  .line 72
    iput-boolean v11, p0, Lcom/rasel/letsread/Updater;->busy:Z
  :L9
  .line 74
    return-void
  :L10
  .line 68
    move-exception v0
    move-object v1, v0
  :L11
  .line 69
    if-eqz v2, :L13
  :L12
    invoke-virtual { v2 }, Landroid/content/pm/PackageInstaller$Session;->abandon()V
  :L13
  .line 70
    iget-object v0, p0, Lcom/rasel/letsread/Updater;->act:Lcom/rasel/letsread/MainActivity;
    new-instance v2, Ljava/lang/StringBuilder;
    invoke-direct { v2 }, Ljava/lang/StringBuilder;-><init>()V
    const-string v3, "LRUpdate.status('failed',"
    invoke-virtual { v2, v3 }, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v2
    invoke-virtual { v1 }, Ljava/lang/Exception;->toString()Ljava/lang/String;
    move-result-object v1
    invoke-static { v1 }, Lcom/rasel/letsread/Updater;->quote(Ljava/lang/String;)Ljava/lang/String;
    move-result-object v1
    invoke-virtual { v2, v1 }, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v1
    const-string v2, ")"
    invoke-virtual { v1, v2 }, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;
    move-result-object v1
    invoke-virtual { v1 }, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v1
    invoke-virtual { v0, v1 }, Lcom/rasel/letsread/MainActivity;->js(Ljava/lang/String;)V
  :L14
  .line 72
    iput-boolean v11, p0, Lcom/rasel/letsread/Updater;->busy:Z
    goto :L9
  :L15
    move-exception v0
    iput-boolean v11, p0, Lcom/rasel/letsread/Updater;->busy:Z
  .line 73
    throw v0
  :L16
  .line 69
    move-exception v0
    goto :L13
  :L17
  .line 68
    move-exception v1
    move-object v2, v0
    goto :L11
  :L18
    move v1, v2
    goto :L5
.end method

.method static quote(Ljava/lang/String;)Ljava/lang/String;
  .registers 10
  .prologue
    const/16 v8, 92
    const/16 v7, 34
    const/16 v6, 32
  .line 77
    new-instance v1, Ljava/lang/StringBuilder;
    const-string v0, "\""
    invoke-direct { v1, v0 }, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V
  .line 78
    invoke-virtual { p0 }, Ljava/lang/String;->toCharArray()[C
    move-result-object v2
    array-length v3, v2
    const/4 v0, 0
  :L0
    if-ge v0, v3, :L5
    aget-char v4, v2, v0
  .line 79
    if-eq v4, v7, :L1
    if-ne v4, v8, :L3
  :L1
    invoke-virtual { v1, v8 }, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;
    move-result-object v5
    invoke-virtual { v5, v4 }, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;
  :L2
  .line 78
    add-int/lit8 v0, v0, 1
    goto :L0
  :L3
  .line 80
    if-ge v4, v6, :L4
    invoke-virtual { v1, v6 }, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;
    goto :L2
  :L4
  .line 81
    invoke-virtual { v1, v4 }, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;
    goto :L2
  :L5
  .line 83
    invoke-virtual { v1, v7 }, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;
    move-result-object v0
    invoke-virtual { v0 }, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;
    move-result-object v0
    return-object v0
.end method

.method public install(Ljava/lang/String;)V
  .annotation runtime Landroid/webkit/JavascriptInterface;
  .end annotation
  .registers 4
  .prologue
  .line 27
    iget-boolean v0, p0, Lcom/rasel/letsread/Updater;->busy:Z
    if-eqz v0, :L1
  :L0
  .line 30
    return-void
  :L1
  .line 28
    const/4 v0, 1
    iput-boolean v0, p0, Lcom/rasel/letsread/Updater;->busy:Z
  .line 29
    new-instance v0, Ljava/lang/Thread;
    new-instance v1, Lcom/rasel/letsread/Updater$1;
    invoke-direct { v1, p0, p1 }, Lcom/rasel/letsread/Updater$1;-><init>(Lcom/rasel/letsread/Updater;Ljava/lang/String;)V
    invoke-direct { v0, v1 }, Ljava/lang/Thread;-><init>(Ljava/lang/Runnable;)V
    invoke-virtual { v0 }, Ljava/lang/Thread;->start()V
    goto :L0
.end method

.method public version()I
  .annotation runtime Landroid/webkit/JavascriptInterface;
  .end annotation
  .registers 2
  .prologue
  .line 23
    const/4 v0, 2
    return v0
.end method
