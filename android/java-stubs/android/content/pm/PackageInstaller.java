package android.content.pm; public class PackageInstaller {
 public static class SessionParams { public SessionParams(int mode){} }
 public static class Session implements java.io.Closeable {
  public java.io.OutputStream openWrite(String name,long off,long len) throws java.io.IOException {return null;}
  public void fsync(java.io.OutputStream o) throws java.io.IOException {}
  public void commit(android.content.IntentSender s){} public void close(){} public void abandon(){} }
 public int createSession(SessionParams p) throws java.io.IOException {return 0;}
 public Session openSession(int id) throws java.io.IOException {return null;} }
