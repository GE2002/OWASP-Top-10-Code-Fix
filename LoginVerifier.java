import org.springframework.security.crypto.argon2.Argon2PasswordEncoder;

public class LoginVerifier {
    private static final Argon2PasswordEncoder PASSWORD_ENCODER =   
            new Argon2PasswordEncoder(16, 32, 1, 19 * 1024, 2);

    public boolean verifyPassword(String inputPassword, String storedPasswordHash) {
        if (inputPassword == null || storedPasswordHash == null) {
            return false;
        }
        return PASSWORD_ENCODER.matches(inputPassword, storedPasswordHash);
    }
    
}