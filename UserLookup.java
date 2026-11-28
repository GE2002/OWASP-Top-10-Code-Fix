import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;

public class UserLookup {
    public String getName(Connection connection, String username)
            throws SQLException {
        String sql = "SELECT username FROM users WHERE username = ?";
        
        try (PreparedStatement statement = connection.prepareStatement(sql)) {
            statement.setString(1, username);

            try (ResultSet result = statement.executeQuery()) {
                return result.next() ? result.getString("username") : null;

            }
        }
    }
}