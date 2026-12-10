// R9 Violation: Public method in Steps class without @Step annotation
// This Java Steps class deliberately violates R9

package com.example.steps;

public class TestR9MissingStepAnnotation {
    
    public void performLogin(String username, String password) {
        // Login logic
    }
    
    public void verifyDashboard() {
        // Verification logic
    }
    
    @Step("This one has annotation")
    public void correctMethod() {
        // This is correct
    }
}
