#!/usr/bin/env python
# Legacy Python 2 code with security vulnerabilities

import os
import pickle
import subprocess

# Hardcoded credentials - VULNERABILITY
API_KEY = "sk-1234567890abcdef"
DATABASE_PASSWORD = "admin123"

class UserManager:
    def __init__(self):
        self.users = {}
    
    # SQL Injection vulnerability
    def get_user(self, user_id):
        query = "SELECT * FROM users WHERE id = " + user_id  # VULNERABILITY
        # Execute query...
        return query
    
    # Command injection vulnerability
    def run_command(self, cmd):
        os.system(cmd)  # VULNERABILITY: Command injection
    
    # Unsafe deserialization
    def load_user_data(self, filename):
        with open(filename, 'rb') as f:
            data = pickle.load(f)  # VULNERABILITY: Unsafe deserialization
        return data
    
    # Code injection vulnerability
    def evaluate_expression(self, expr):
        result = eval(expr)  # VULNERABILITY: Code injection
        return result
    
    # Unsafe subprocess call
    def execute_script(self, script_name):
        subprocess.call(script_name, shell=True)  # VULNERABILITY: Shell injection

# Legacy Python 2 style print
def display_message(msg):
    print "Message: " + msg  # Python 2 syntax

# No type hints
def calculate_total(items):
    total = 0
    for item in items:
        total = total + item
    return total

# Old-style string formatting
def format_user_info(name, age):
    return "User: %s, Age: %d" % (name, age)

# No context manager for file operations
def read_file(filename):
    f = open(filename, 'r')
    content = f.read()
    # File not properly closed - resource leak
    return content

# Main execution
if __name__ == "__main__":
    manager = UserManager()
    
    # Unsafe operations
    user_id = raw_input("Enter user ID: ")
    user = manager.get_user(user_id)
    
    print "User data:", user

# Made with Bob
