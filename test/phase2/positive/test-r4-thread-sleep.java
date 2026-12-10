// R4 Violation: Hardcoded Thread.sleep() without polling loop
// This Java test deliberately violates R4 by using Thread.sleep() without polling

package com.example.test;

import org.junit.jupiter.api.Test;

public class TestR4ThreadSleepViolation {
    
    @Test
    public void testWithHardcodedSleep() {
        // ❌ R4 VIOLATION: Thread.sleep() without polling loop
        Thread.sleep(5000);
        
        // Some test logic
        String result = performAction();
        assert result != null;
    }
    
    private String performAction() {
        return "result";
    }
}
