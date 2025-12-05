"""
TikTok DM Sender Module (Fixed Version)
Mengirim Direct Message ke TikTok menggunakan cookies dari browser session.
"""
import json
import requests
from typing import Optional, Dict, Any, List
import time
import random
import re


class TikTokDM:
    def __init__(self, cookies: list):
        """
        Initialize TikTok DM sender dengan cookies.
        
        Args:
            cookies: List of cookie dictionaries
        """
        self.session = requests.Session()
        self.cookies_list = cookies
        self._set_cookies(cookies)
        self._set_headers()
        
    def _set_cookies(self, cookies: list):
        """Set cookies ke session."""
        for cookie in cookies:
            self.session.cookies.set(
                cookie["name"],
                cookie["value"],
                domain=cookie.get("domain", ".tiktok.com"),
                path=cookie.get("path", "/")
            )
    
    def _set_headers(self):
        """Set headers seperti browser asli."""
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Accept": "application/json, text/plain, */*",
            "Accept-Language": "en-US,en;q=0.9,id;q=0.8",
            "Accept-Encoding": "gzip, deflate, br",
            "Referer": "https://www.tiktok.com/",
            "Origin": "https://www.tiktok.com",
            "Sec-Ch-Ua": '"Not_A Brand";v="8", "Chromium";v="120", "Google Chrome";v="120"',
            "Sec-Ch-Ua-Mobile": "?0",
            "Sec-Ch-Ua-Platform": '"macOS"',
            "Sec-Fetch-Dest": "empty",
            "Sec-Fetch-Mode": "cors",
            "Sec-Fetch-Site": "same-origin",
        })
    
    def _get_cookie_value(self, name: str) -> Optional[str]:
        """Get cookie value by name."""
        for cookie in self.cookies_list:
            if cookie["name"] == name:
                return cookie["value"]
        return self.session.cookies.get(name)
    
    def _get_mstoken(self) -> Optional[str]:
        """Get msToken from cookies."""
        return self._get_cookie_value("msToken")
    
    def verify_cookies(self) -> Dict[str, Any]:
        """
        Verify essential cookies exist.
        
        Returns:
            Dict with verification status
        """
        essential_cookies = ["sessionid", "sid_tt", "uid_tt"]
        found = []
        missing = []
        
        for name in essential_cookies:
            value = self._get_cookie_value(name)
            if value:
                found.append(name)
            else:
                missing.append(name)
        
        return {
            "valid": len(missing) == 0,
            "found": found,
            "missing": missing
        }
    
    def get_user_info(self, username: str) -> Optional[Dict[str, Any]]:
        """
        Get user info by username.
        
        Args:
            username: TikTok username (without @)
            
        Returns:
            Dict with user info or None
        """
        try:
            print(f"🔍 Looking up user @{username}...")
            
            # Scrape from profile page (works for public profiles)
            profile_url = f"https://www.tiktok.com/@{username}"
            
            # Use a clean session for profile lookup
            response = requests.get(
                profile_url,
                headers={
                    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
                },
                timeout=10
            )
            
            if response.status_code == 200:
                html = response.text
                
                # Extract user ID from HTML
                user_id_match = re.search(r'"id"\s*:\s*"(\d+)"', html)
                sec_uid_match = re.search(r'"secUid"\s*:\s*"([^"]+)"', html)
                unique_id_match = re.search(r'"uniqueId"\s*:\s*"([^"]+)"', html)
                
                if user_id_match:
                    user_id = user_id_match.group(1)
                    print(f"✅ Found user ID: {user_id}")
                    
                    return {
                        "user": {
                            "id": user_id,
                            "uniqueId": unique_id_match.group(1) if unique_id_match else username,
                            "secUid": sec_uid_match.group(1) if sec_uid_match else ""
                        }
                    }
            
            print(f"❌ Could not find user @{username}")
            return None
            
        except Exception as e:
            print(f"❌ Error getting user info: {e}")
            return None
    
    def get_inbox(self) -> Optional[List[Dict]]:
        """
        Get message inbox/conversations.
        
        Returns:
            List of conversations or None
        """
        try:
            # TikTok IM API
            url = "https://www.tiktok.com/api/im/overview/"
            
            response = self.session.get(url, timeout=10)
            
            print(f"📬 Inbox API status: {response.status_code}")
            
            if response.status_code == 200:
                try:
                    data = response.json()
                    return data
                except:
                    pass
            
            return None
            
        except Exception as e:
            print(f"❌ Error getting inbox: {e}")
            return None
    
    def open_message_page(self) -> Dict[str, Any]:
        """
        Open TikTok messages page to initialize session.
        
        Returns:
            Dict with status
        """
        try:
            url = "https://www.tiktok.com/messages"
            
            response = self.session.get(url, timeout=15)
            
            print(f"📱 Messages page status: {response.status_code}")
            
            if response.status_code == 200:
                return {
                    "success": True,
                    "message": "Messages page loaded"
                }
            else:
                return {
                    "success": False,
                    "message": f"HTTP {response.status_code}"
                }
                
        except Exception as e:
            return {
                "success": False,
                "message": str(e)
            }
    
    def send_message_via_web(self, username: str, message: str) -> Dict[str, Any]:
        """
        Attempt to send message using web interface simulation.
        This is a best-effort approach since TikTok's DM API is complex.
        
        Args:
            username: Target username
            message: Message to send
            
        Returns:
            Dict with status
        """
        try:
            print(f"📨 Attempting to send message to @{username}")
            
            # Step 1: Get user info
            user_info = self.get_user_info(username)
            
            if not user_info:
                return {
                    "success": False,
                    "message": f"Could not find user @{username}"
                }
            
            user_id = user_info.get("user", {}).get("id")
            sec_uid = user_info.get("user", {}).get("secUid", "")
            
            print(f"✅ Found user: @{username} (ID: {user_id})")
            
            # Step 2: Open messages page to get proper session
            self.open_message_page()
            
            # Add delay to simulate human behavior
            time.sleep(random.uniform(1, 2))
            
            # Step 3: Try different IM endpoints
            # TikTok's IM system uses WebSocket, but we can try HTTP fallback
            
            endpoints = [
                "https://www.tiktok.com/api/im/message/send/",
                "https://www.tiktok.com/api/im/send/",
            ]
            
            payload = {
                "receiver_id": user_id,
                "receiver_sec_uid": sec_uid,
                "content": message,
                "text": message,
                "type": "text",
            }
            
            for endpoint in endpoints:
                try:
                    response = self.session.post(
                        endpoint,
                        json=payload,
                        timeout=10
                    )
                    
                    print(f"📡 Endpoint {endpoint}: {response.status_code}")
                    
                    if response.status_code == 200:
                        try:
                            result = response.json()
                            if result.get("status_code") == 0:
                                return {
                                    "success": True,
                                    "message": "Message sent successfully",
                                    "response": result
                                }
                        except:
                            pass
                except:
                    continue
            
            # If all endpoints fail, return info about what we tried
            return {
                "success": False,
                "message": "Could not send message via API - TikTok may require WebSocket",
                "user_found": True,
                "user_id": user_id,
                "note": "Consider using browser automation for actual DM sending"
            }
            
        except Exception as e:
            return {
                "success": False,
                "message": f"Error: {str(e)}"
            }
    
    def ping_session(self) -> Dict[str, Any]:
        """
        Ping session untuk keep-alive.
        Simply verify cookies are valid and make a request to TikTok.
        
        Returns:
            Dict dengan status session
        """
        try:
            # Step 1: Verify essential cookies exist
            cookie_check = self.verify_cookies()
            
            if not cookie_check["valid"]:
                return {
                    "success": False,
                    "message": f"Missing cookies: {cookie_check['missing']}",
                    "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
                }
            
            print(f"🍪 Essential cookies found: {cookie_check['found']}")
            
            # Step 2: Make a request to TikTok
            url = "https://www.tiktok.com/foryou"
            response = self.session.get(url, timeout=15)
            
            print(f"📡 TikTok response: {response.status_code}")
            
            if response.status_code == 200:
                # Get uid from cookies for confirmation
                uid = self._get_cookie_value("uid_tt")
                
                return {
                    "success": True,
                    "message": "Session aktif - cookies valid",
                    "uid": uid[:20] + "..." if uid else "Unknown",
                    "cookies_valid": True,
                    "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
                }
            else:
                return {
                    "success": False,
                    "message": f"HTTP Error: {response.status_code}",
                    "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
                }
                
        except Exception as e:
            return {
                "success": False,
                "message": f"Error: {str(e)}",
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
            }


def load_cookies_from_file(file_path: str) -> list:
    """Load cookies dari file JSON."""
    with open(file_path, 'r') as f:
        return json.load(f)


def load_cookies_from_env(env_value: str) -> list:
    """Load cookies dari environment variable (JSON string)."""
    return json.loads(env_value)
