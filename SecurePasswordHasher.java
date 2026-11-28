import org.springframework.security.crypto.argon2.Argon2PasswordEncoder;

public  class SecurePasswordHasher {
    private  static final Argon2PasswordEncoder PASSWORD_ENCODER = 
        new Argon2PasswordEncoder(16, 32, 1, 19 * 1024, 2);

    public String hashPassword(String password) {
        return PASSWORD_ENCODER.encode(password);
    }
}