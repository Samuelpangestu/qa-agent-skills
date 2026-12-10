// R4 Clean: Thread.sleep() with polling loop
// This Java test follows R4 by using Thread.sleep() inside polling loop

package com.example.test;

import org.junit.jupiter.api.Test;

public class TestR4ThreadSleepClean {
    
    @Test
    public void testWithPollingLoop() {
        // ✅ R4 COMPLIANT: Thread.sleep() inside polling loop with timeout
        long startTime = System.currentTimeMillis();
        long timeout = 10000;
        long pollInterval = 1000;
        
        boolean success = false;
        while (System.currentTimeMillis() - startTime < timeout) {
            try {
                String result = performAction();
                if (result != null && result.equals("success")) {
                    success = true;
                    break;
                }
            } catch (Exception e) {
                // Continue polling
            }
            Thread.sleep(pollInterval);
        }
        
        if (!success) {
            throw new AssertionError("Operation did not complete within timeout");
        }
    }
    
    private String performAction() {
        return "success";
    }
}
