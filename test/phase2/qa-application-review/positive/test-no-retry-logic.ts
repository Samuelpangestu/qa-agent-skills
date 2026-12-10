// Sample application code without retry logic
import axios from 'axios';

export async function callExternalAPI(url: string) {
  // QA-PRD-004 VIOLATION: No retry logic
  // QA-PRD-004 VIOLATION: No timeout configuration
  const response = await axios.get(url);
  return response.data;
}
