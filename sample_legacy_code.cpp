#include <iostream>
#include <string.h>
#include <stdlib.h>

using namespace std;

// Legacy C++ code with potential vulnerabilities
class UserManager {
private:
    char username[50];
    char password[50];
    int* userData;
    
public:
    UserManager() {
        userData = (int*)malloc(100 * sizeof(int));
    }
    
    // Unsafe string copy - buffer overflow risk
    void setUsername(char* name) {
        strcpy(username, name);  // VULNERABILITY: No bounds checking
    }
    
    // Unsafe string formatting
    void displayUser(char* format) {
        char buffer[100];
        sprintf(buffer, format, username);  // VULNERABILITY: Format string
        cout << buffer << endl;
    }
    
    // SQL injection risk
    string buildQuery(string userId) {
        string query = "SELECT * FROM users WHERE id = " + userId;  // VULNERABILITY: SQL injection
        return query;
    }
    
    // Memory leak - no destructor
    void processData() {
        int* tempData = (int*)malloc(50 * sizeof(int));  // VULNERABILITY: Memory leak
        // No free() called
        for(int i = 0; i < 50; i++) {
            tempData[i] = i * 2;
        }
    }
    
    // Unsafe type casting
    void convertData(void* data) {
        int* intData = (int*)data;  // VULNERABILITY: C-style cast
        cout << *intData << endl;
    }
};

// Global function with system call
void executeCommand(char* cmd) {
    system(cmd);  // VULNERABILITY: Command injection
}

int main() {
    UserManager manager;
    
    char name[] = "JohnDoe";
    manager.setUsername(name);
    
    string userId = "123";
    string query = manager.buildQuery(userId);
    
    cout << "Query: " << query << endl;
    
    manager.processData();
    
    return 0;
}

// Made with Bob
