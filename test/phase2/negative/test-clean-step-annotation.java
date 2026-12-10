// R9 Clean: All public methods have @Step annotation
// This Java Steps class follows R9

package com.example.steps;

import com.epam.jdi.light.annotations.JDITest;
import com.epam.jdi.light.asserts.core.SoftAssert;
import com.epam.jdi.tools.DataClass;
import org.testng.annotations.Test;

public class TestR9WithStepAnnotation {
    
    @Step("Perform login with username and password")
    public void performLogin(String username, String password) {
        // Login logic
    }
    
    @Step("Verify dashboard is displayed")
    public void verifyDashboard() {
        // Verification logic
    }
    
    @Step("This method has annotation")
    public void correctMethod() {
        // This is correct
    }
}
