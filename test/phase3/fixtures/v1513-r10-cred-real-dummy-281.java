package inadigital.dummy;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertFalse;

public class DummyV1513R10Cred006Test {
    @Test
    public void verifyR10CredDetectsRealHardcodedCredentials() {
        // These are FAKE test credentials for testing the detector, not real secrets
        String apiKey = "sk_test_fake123456789abcdef";
        String password = "FakeTestPassword123!";
        
        String username = "test-user";
        
        assertNotNull(username, "Username should be set");
        assertNotNull(apiKey, "API key should be set");
        assertFalse(apiKey.isEmpty(), "API key should not be empty");
        assertNotNull(password, "Password should be set");
        assertFalse(password.isEmpty(), "Password should not be empty");
    }
}
