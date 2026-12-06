# Test Cases – Caesar Cipher Tool

## 1. Encryption Tests

| ID | Test Description | Input Message | Shift Key | Expected Output |
|---|---|---|---:|---|
| TC-01 | Encrypt lowercase letters | `abc` | 3 | `def` |
| TC-02 | Encrypt uppercase letters | `ABC` | 3 | `DEF` |
| TC-03 | Encrypt mixed-case text | `Hello World` | 3 | `Khoor Zruog` |
| TC-04 | Uppercase alphabet wrap-around | `XYZ` | 3 | `ABC` |
| TC-05 | Lowercase alphabet wrap-around | `xyz` | 3 | `abc` |
| TC-06 | Preserve spaces and special characters | `Hello, Dhaka!` | 3 | `Khoor, Gkdnd!` |
| TC-07 | Preserve numbers and symbols | `Python 123!` | 5 | `Udymts 123!` |
| TC-08 | Encrypt using the minimum valid key | `abc` | 1 | `bcd` |
| TC-09 | Encrypt using the maximum valid key | `abc` | 25 | `zab` |

## 2. Decryption Tests

| ID | Test Description | Input Message | Shift Key | Expected Output |
|---|---|---|---:|---|
| TC-10 | Decrypt lowercase letters | `def` | 3 | `abc` |
| TC-11 | Decrypt uppercase letters | `DEF` | 3 | `ABC` |
| TC-12 | Decrypt alphabet wrap-around | `ABC` | 3 | `XYZ` |
| TC-13 | Decrypt mixed-case text with punctuation | `Khoor, Gkdnd!` | 3 | `Hello, Dhaka!` |

## 3. Encryption and Decryption Consistency

| ID | Test Description | Input | Expected Output |
|---|---|---|---|
| TC-14 | Verify encryption followed by decryption | `Hello, Dhaka!`, Key: `3` | Original message: `Hello, Dhaka!` |

## 4. Input Validation and Menu Tests

| ID | Test Description | Input | Expected Result |
|---|---|---|---|
| TC-15 | Reject shift key below the valid range | `0` | Display an error message and return to the menu. |
| TC-16 | Reject shift key above the valid range | `30` | Display an error message and return to the menu. |
| TC-17 | Reject non-numeric shift key | `abc` | Display a whole-number validation message and return to the menu. |
| TC-18 | Handle empty message | Empty input | Display an empty input warning and return to the menu. |
| TC-19 | Handle whitespace-only message | Spaces only | Display an empty input warning and return to the menu. |
| TC-20 | Handle invalid menu selection | `5` | Display an invalid option message and show the menu again. |
| TC-21 | Exit the application | `3` | Display the exit confirmation and terminate the program. |

## 5. Test Execution Summary

| Category | Total Test Cases |
|---|---:|
| Encryption | 9 |
| Decryption | 4 |
| Encryption/Decryption Consistency | 1 |
| Input Validation and Menu | 7 |
| **Total** | **21** |

## Test Execution Status

All test cases are initially marked as not executed. Update their status after running the corresponding tests.

| Test Case Range | Status |
|---|---|
| TC-01 – TC-09 | Not Run |
| TC-10 – TC-13 | Not Run |
| TC-14 | Not Run |
| TC-15 – TC-21 | Not Run |