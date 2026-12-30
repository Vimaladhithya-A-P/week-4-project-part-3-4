# Failure cases (run each manually and confirm)
| Failure case | How to trigger | Status code | Message |
|---|---|---|---|
| Wrong file type | upload a .txt | 415 | Only PDF files are allowed. |
| Empty file | upload a 0-byte PDF | 400 | The uploaded file is empty. |
| File over 5 MB | upload a large PDF | 413 | File size exceeds the 5 MB limit. |
| Resume too long | resume_text over 24,000 characters | 413 | Resume exceeds the 6000 token limit. |
| Empty job description | send spaces | 400 | Job description cannot be empty. |
| Missing API key | remove key, restart | 503 | The analysis service is not configured. |
| Wrong API key | set a bad key | 502 | Resume analysis failed. Please contact support. (Google may report this as another 4xx; still 502) |
| Timeout / network down | disconnect internet | 503 | Could not reach the AI service / timed out. |
| Rate limit | exceed quota | 503 | The AI service is busy (rate limit). Please try again later. |
| Invalid JSON (mocked in tests) | pytest | 502 | The AI returned an invalid response. Please try again. |

