import java.sql.*;
import java.io.*;

// Legacy Java code with potential vulnerabilities
public class UserService {
    private Connection dbConnection;
    private String username;
    private String password;
    
    public UserService() {
        try {
            Class.forName("com.mysql.jdbc.Driver");
            dbConnection = DriverManager.getConnection(
                "jdbc:mysql://localhost:3306/mydb", "root", "password"
            );
        } catch (Exception e) {
            e.printStackTrace();
        }
    }
    
    // SQL Injection vulnerability
    public User getUserById(String userId) {
        User user = null;
        try {
            Statement stmt = dbConnection.createStatement();
            // VULNERABILITY: SQL Injection - string concatenation
            String query = "SELECT * FROM users WHERE id = '" + userId + "'";
            ResultSet rs = stmt.executeQuery(query);
            
            if (rs.next()) {
                user = new User();
                user.setId(rs.getInt("id"));
                user.setName(rs.getString("name"));
            }
        } catch (SQLException e) {
            e.printStackTrace();
        }
        return user;
    }
    
    // Command injection vulnerability
    public void executeSystemCommand(String command) {
        try {
            // VULNERABILITY: Command injection
            Runtime.getRuntime().exec(command);
        } catch (IOException e) {
            e.printStackTrace();
        }
    }
    
    // Hardcoded credentials
    public boolean authenticate(String user, String pass) {
        // VULNERABILITY: Hardcoded credentials
        if (user.equals("admin") && pass.equals("admin123")) {
            return true;
        }
        return false;
    }
    
    // Unsafe deserialization
    public Object deserializeObject(String filename) {
        Object obj = null;
        try {
            FileInputStream fileIn = new FileInputStream(filename);
            ObjectInputStream in = new ObjectInputStream(fileIn);
            // VULNERABILITY: Unsafe deserialization
            obj = in.readObject();
            in.close();
            fileIn.close();
        } catch (Exception e) {
            e.printStackTrace();
        }
        return obj;
    }
    
    // Missing input validation
    public void updateUserEmail(String userId, String email) {
        try {
            Statement stmt = dbConnection.createStatement();
            // VULNERABILITY: No input validation
            String query = "UPDATE users SET email = '" + email + 
                          "' WHERE id = " + userId;
            stmt.executeUpdate(query);
        } catch (SQLException e) {
            e.printStackTrace();
        }
    }
    
    // Resource leak - connection not closed
    public void processUsers() {
        try {
            Statement stmt = dbConnection.createStatement();
            ResultSet rs = stmt.executeQuery("SELECT * FROM users");
            
            while (rs.next()) {
                System.out.println(rs.getString("name"));
            }
            // VULNERABILITY: Resources not properly closed
        } catch (SQLException e) {
            e.printStackTrace();
        }
    }
    
    public static void main(String[] args) {
        UserService service = new UserService();
        
        // Example usage
        User user = service.getUserById("123");
        if (user != null) {
            System.out.println("User found: " + user.getName());
        }
        
        service.processUsers();
    }
}

class User {
    private int id;
    private String name;
    private String email;
    
    public int getId() { return id; }
    public void setId(int id) { this.id = id; }
    
    public String getName() { return name; }
    public void setName(String name) { this.name = name; }
    
    public String getEmail() { return email; }
    public void setEmail(String email) { this.email = email; }
}

// Made with Bob
