package android.app; public class Activity extends android.content.Context {
 protected void onCreate(android.os.Bundle b){} protected void onNewIntent(android.content.Intent i){} protected void onPause(){} protected void onResume(){}
 public android.view.Window getWindow(){return null;} public void setContentView(android.view.View v){}
 public final void runOnUiThread(Runnable r){} public void startActivity(android.content.Intent i){}
 public android.content.pm.PackageManager getPackageManager(){return null;} public android.content.Intent getIntent(){return null;}
 public void onBackPressed(){} }
