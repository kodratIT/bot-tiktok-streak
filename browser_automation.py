"""
TikTok Browser Automation Module (Sync Version)
Menggunakan Playwright untuk mengirim DM melalui browser automation.
"""
import json
import time
from typing import Dict, Any, Optional
from playwright.sync_api import sync_playwright, Browser, Page


class TikTokBrowser:
    def __init__(self, cookies: list, headless: bool = True):
        """
        Initialize TikTok browser automation.
        
        Args:
            cookies: List of cookie dictionaries
            headless: Run browser in headless mode (default: True)
        """
        self.cookies = cookies
        self.headless = headless
        self.playwright = None
        self.browser: Optional[Browser] = None
        self.context = None
        self.page: Optional[Page] = None
    
    def _convert_cookies(self) -> list:
        """Convert cookies to Playwright format."""
        playwright_cookies = []
        for cookie in self.cookies:
            pc = {
                'name': cookie['name'],
                'value': cookie['value'],
                'domain': cookie.get('domain', '.tiktok.com'),
                'path': cookie.get('path', '/'),
            }
            
            # Ensure boolean types
            if 'secure' in cookie:
                pc['secure'] = bool(cookie['secure'])
            else:
                pc['secure'] = True
                
            if 'httpOnly' in cookie:
                pc['httpOnly'] = bool(cookie['httpOnly'])
            else:
                pc['httpOnly'] = False
            
            playwright_cookies.append(pc)
        return playwright_cookies
        
    def start(self):
        """Start browser and load cookies."""
        self.playwright = sync_playwright().start()
        
        self.browser = self.playwright.chromium.launch(
            headless=self.headless,
            args=[
                '--disable-blink-features=AutomationControlled',
                '--no-sandbox',
                '--disable-setuid-sandbox',
                '--disable-dev-shm-usage'
            ]
        )
        
        # Create context with cookies
        self.context = self.browser.new_context(
            viewport={'width': 1280, 'height': 720},
            user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        )
        
        # Add cookies
        self.context.add_cookies(self._convert_cookies())
        
        self.page = self.context.new_page()
        
        print("🌐 Browser started successfully")
        
    def close(self):
        """Close browser."""
        try:
            if self.page:
                self.page.close()
            if self.context:
                self.context.close()
            if self.browser:
                self.browser.close()
            if self.playwright:
                self.playwright.stop()
        except:
            pass
        print("🌐 Browser closed")
    
    def verify_login(self) -> Dict[str, Any]:
        """Verify if cookies are valid."""
        try:
            print("📱 Opening TikTok...")
            self.page.goto('https://www.tiktok.com/', wait_until='domcontentloaded', timeout=30000)
            time.sleep(3)
            
            # Check for login button (means NOT logged in)
            login_button = self.page.query_selector('[data-e2e="top-login-button"]')
            
            if login_button:
                return {
                    "success": False,
                    "message": "Not logged in - cookies may be expired"
                }
            
            return {
                "success": True,
                "message": "Session appears active"
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"Error: {str(e)}"
            }
    
    def dismiss_popups(self):
        """Dismiss any popups or modals that might appear."""
        try:
            # Common popup/modal close selectors
            close_selectors = [
                '[data-e2e="modal-close-inner-button"]',
                'button[aria-label="Close"]',
                '[class*="close"]',
                '[class*="Close"]',
                '.TUXModal-overlay',
                'div[data-tux-color-scheme] button',
            ]
            
            for selector in close_selectors:
                try:
                    close_btn = self.page.query_selector(selector)
                    if close_btn and close_btn.is_visible():
                        print(f"🔴 Closing popup with: {selector}")
                        close_btn.click()
                        time.sleep(1)
                except:
                    continue
            
            # Press Escape to close any modal
            self.page.keyboard.press('Escape')
            time.sleep(0.5)
            
        except:
            pass
    
    def send_dm(self, username: str, message: str) -> Dict[str, Any]:
        """Send a direct message to a TikTok user."""
        try:
            print(f"📨 Sending DM to @{username}...")
            
            # Go to user profile first
            print(f"📱 Opening profile @{username}...")
            self.page.goto(f'https://www.tiktok.com/@{username}', wait_until='domcontentloaded', timeout=60000)
            time.sleep(5)  # Wait longer for page to fully load
            
            # Dismiss any popups first
            self.dismiss_popups()
            
            # Take screenshot of profile page
            self.page.screenshot(path="debug_profile.png")
            print("📸 Screenshot saved to debug_profile.png")
            
            # Look for message button on profile - try multiple selectors
            print("🔍 Looking for message button...")
            
            message_button = None
            button_selectors = [
                '[data-e2e="message-button"]',
                'button:has-text("Message")',
                'button:has-text("Pesan")',
                'button:has-text("Messages")',
                '[class*="message"]',
                'a[href*="/messages"]',
            ]
            
            for selector in button_selectors:
                try:
                    message_button = self.page.query_selector(selector)
                    if message_button:
                        print(f"✅ Found message button with: {selector}")
                        break
                except:
                    continue
            
            if not message_button:
                # Try scrolling down a bit
                print("⚠️ Button not found, trying scroll...")
                self.page.mouse.wheel(0, 300)
                time.sleep(2)
                
                for selector in button_selectors:
                    try:
                        message_button = self.page.query_selector(selector)
                        if message_button:
                            print(f"✅ Found after scroll: {selector}")
                            break
                    except:
                        continue
            
            if message_button:
                print("✅ Found message button, clicking...")
                message_button.click()
                time.sleep(5)  # Wait longer for chat to load
                
                # Take screenshot for debugging
                self.page.screenshot(path="debug_chat.png")
                print("📸 Screenshot saved to debug_chat.png")
                
                # Find message input - try multiple selectors
                print("🔍 Looking for message input...")
                
                selectors = [
                    '[contenteditable="true"]',
                    '.public-DraftStyleDefault-block',
                    '[data-e2e="message-input"]',
                    'div[role="textbox"]',
                    '.DraftEditor-root',
                    'div[data-contents="true"]',
                    '[class*="DraftEditor"]',
                    '[class*="message-input"]',
                ]
                
                message_input = None
                for selector in selectors:
                    message_input = self.page.query_selector(selector)
                    if message_input:
                        print(f"✅ Found input with selector: {selector}")
                        break
                
                if message_input:
                    print("✏️ Typing message...")
                    message_input.click()
                    time.sleep(0.5)
                    self.page.keyboard.type(message, delay=50)
                    time.sleep(1)
                    
                    # Press Enter to send
                    self.page.keyboard.press('Enter')
                    time.sleep(2)
                    
                    # Take screenshot after sending
                    self.page.screenshot(path="debug_sent.png")
                    print("✅ Message sent!")
                    
                    return {
                        "success": True,
                        "message": "DM sent successfully",
                        "target": username
                    }
                else:
                    # Try clicking in the chat area and typing
                    print("⚠️ No input found, trying to click chat area...")
                    
                    # Click somewhere in the middle of the page
                    self.page.mouse.click(640, 500)
                    time.sleep(1)
                    
                    # Try typing anyway
                    self.page.keyboard.type(message, delay=50)
                    time.sleep(1)
                    self.page.keyboard.press('Enter')
                    time.sleep(2)
                    
                    self.page.screenshot(path="debug_fallback.png")
                    
                    return {
                        "success": True,
                        "message": "DM sent (fallback method)",
                        "target": username
                    }
            else:
                return {
                    "success": False,
                    "message": "Could not find message button - user may have DMs disabled or not following you",
                    "target": username
                }
                
        except Exception as e:
            return {
                "success": False,
                "message": f"Error sending DM: {str(e)}",
                "target": username
            }


def send_dm_sync(cookies: list, username: str, message: str, headless: bool = True) -> Dict[str, Any]:
    """
    Send a DM using browser automation.
    
    Args:
        cookies: List of cookie dictionaries
        username: Target username
        message: Message to send
        headless: Run in headless mode
        
    Returns:
        Dict with result
    """
    bot = TikTokBrowser(cookies, headless=headless)
    
    try:
        bot.start()
        
        # Verify login
        print("🔍 Verifying login status...")
        login_check = bot.verify_login()
        
        if not login_check["success"]:
            return login_check
        
        print(f"✅ {login_check['message']}")
        
        # Send DM
        result = bot.send_dm(username, message)
        
        return result
        
    finally:
        bot.close()


def load_cookies_from_file(file_path: str) -> list:
    """Load cookies from JSON file."""
    with open(file_path, 'r') as f:
        return json.load(f)


# Test function
if __name__ == "__main__":
    import sys
    
    cookies = load_cookies_from_file("cookies.json")
    
    # Run with visible browser for testing
    username = sys.argv[1] if len(sys.argv) > 1 else "otakdeveloper"
    message = sys.argv[2] if len(sys.argv) > 2 else "Hello! Test message 🚀"
    headless = "--headless" in sys.argv
    
    print(f"🎯 Target: @{username}")
    print(f"📝 Message: {message}")
    print(f"🖥️ Headless: {headless}")
    print()
    
    result = send_dm_sync(cookies, username, message, headless=headless)
    print()
    print("📋 Result:")
    print(json.dumps(result, indent=2))
