package android.content; public class Intent implements android.os.Parcelable {
 public Intent(Context c, Class<?> k){} public Intent setAction(String a){return this;} public String getAction(){return null;}
 public int getIntExtra(String n,int d){return 0;} public String getStringExtra(String n){return null;}
 public android.os.Parcelable getParcelableExtra(String n){return null;} public Intent addFlags(int f){return this;} }
