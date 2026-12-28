package org.konradszewcctvg.oc;
import android.security.keystore.KeyGenParameterSpec;
import android.security.keystore.KeyProperties;
import java.security.KeyStore;
import javax.crypto.*;
import javax.crypto.spec.GCMParameterSpec;
import java.io.IOException;
import java.nio.ByteBuffer;
final class Vault {
 private static final String NAME="oc12.state.v1";
 private static final int MAGIC=0x4f433201;
 static synchronized SecretKey key(boolean create)throws Exception {
  KeyStore ks=KeyStore.getInstance("AndroidKeyStore");
  ks.load(null);
  if(ks.containsAlias(NAME))return (SecretKey)ks.getKey(NAME,null);
  if(!create)throw new IOException("Brak klucza");
  KeyGenerator gen=KeyGenerator.getInstance("AES","AndroidKeyStore");
  gen.init(new KeyGenParameterSpec.Builder(NAME,KeyProperties.PURPOSE_ENCRYPT|KeyProperties.PURPOSE_DECRYPT)
    .setKeySize(256).setBlockModes(KeyProperties.BLOCK_MODE_GCM).setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE).build());
  return gen.generateKey();
 }
 static byte[] seal(byte[] b)throws Exception{
  if(b.length>(64<<20))throw new IOException("Limit zapisu");
  Cipher c=Cipher.getInstance("AES/GCM/NoPadding");
  c.init(Cipher.ENCRYPT_MODE,key(true));
  byte[] iv=c.getIV(), data=c.doFinal(b);
  if(iv.length!=12)throw new IOException("IV");
  return ByteBuffer.allocate(16+data.length).putInt(MAGIC).put(iv).put(data).array();
 }
 static byte[] open(byte[] b)throws Exception{
  if(b.length<32||ByteBuffer.wrap(b).getInt()!=MAGIC)throw new IOException("Format");
  Cipher c=Cipher.getInstance("AES/GCM/NoPadding");
  c.init(Cipher.DECRYPT_MODE,key(false),new GCMParameterSpec(128,b,4,12));
  return c.doFinal(b,16,b.length-16);
 }
}
