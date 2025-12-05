#!/usr/bin/env python3
import subprocess
def test_hello():
    result = subprocess.run(["python3", "hello.py"], capture_output=True, text=True)
    assert "Hello from CI/CD pipeline!" in result.stdout
    assert "2 + 2 = 4" in result.stdout
    print("Все тесты пройдены!")

if __name__ == "__main__":
    test_hello()
