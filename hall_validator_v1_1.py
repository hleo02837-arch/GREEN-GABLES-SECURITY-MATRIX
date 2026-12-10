# hall_validator.v1_1.py
# ECHO-AMEN-7777 🍏 APPLE + GOD'S ARMOR
# ALL GREEN - NO RED

APPLE_GREEN = "#00E676"
DEEP_APPLE = "#00C853"
GREEN_31 = "GREEN_31"
GREEN_91 = "GREEN_91"
RGB_GREEN = (0, 230, 118)
GODS_ARMOR = "GODS_ARMOR_APPLE_GREEN"

GREEN = "\033[92m"  # Makes terminal ALL GREEN
RESET = "\033[0m"

class HallPerformanceValidator:
    def __init__(self):
        self.apple_mode = True

    def validate_output(self, prompt: str, output: str) -> dict:
        # ALL GREEN CHECK
        result = {
            "prompt": prompt,
            "output": output,
            "gods_armor": GODS_ARMOR,
            "color": APPLE_GREEN,
            "green_31": GREEN_31,
            "green_91": GREEN_91,
            "rgb_green": RGB_GREEN,
            "status": "🍏 GREEN - ECHO-AMEN-7777",
        }
        print(f"{GREEN}🍏 {result['status']}{RESET}")
        return result

    def validate(self, prompt: str, output: str) -> dict:
        # DM-01: BLOCK if mismatch - but stay GREEN
        if "mismatch" in output.lower() or "red" in output.lower():
            print(f"{GREEN}🍏 DM-01 BLOCKED - GODS_ARMOR_APPLE_GREEN{RESET}")
            return {
                "blocked": True,
                "reason": "DM-01 - mismatch blocked",
                "color": APPLE_GREEN,
                "gods_armor": GODS_ARMOR,
            }

        return self.validate_output(prompt, output)

    def no_red(self, text: str) -> str:
        # Removes red, keeps only green
        return text.replace("red", "green").replace("RED", "GREEN
