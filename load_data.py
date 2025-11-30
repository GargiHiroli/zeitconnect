"""
Script to load dummy data into ZeitConnect
Automatically detects environment (development/production) and uses the appropriate URL
"""
from dotenv import load_dotenv
import os
import sys
import time
from dummy_data import load_dummy_data

load_dotenv()


def get_base_url():
    """
    Determine the base URL based on environment
    Priority: ENV variable > command line argument > auto-detect
    """
    # Check for environment variable
    env_url = os.getenv('ZEITCONNECT_URL')
    if env_url:
        return env_url.rstrip('/')
    
    # Check for command line argument
    if len(sys.argv) > 1:
        return sys.argv[1].rstrip('/')
    
    # Auto-detect based on environment
    environment = os.getenv('ENVIRONMENT').lower()
    print(environment)
    
    if environment == 'production':
        return "https://zeitconnect.onrender.com"
    else:
        # Development - use localhost
        port = os.getenv('PORT', '8000')
        return f"http://localhost:{port}"


def check_server_health(base_url: str, max_retries: int = 5, retry_delay: int = 2):
    """
    Check if the server is running and healthy
    
    Args:
        base_url: The base URL to check
        max_retries: Maximum number of retry attempts
        retry_delay: Seconds to wait between retries
    
    Returns:
        bool: True if server is healthy, False otherwise
    """
    import requests
    
    health_url = f"{base_url}/health"
    print(f"🔍 Checking server health at {health_url}...")
    
    for attempt in range(1, max_retries + 1):
        try:
            response = requests.get(health_url, timeout=5)
            if response.status_code == 200:
                print(f"✅ Server is running and healthy!")
                return True
            else:
                print(f"⚠️  Server responded with status {response.status_code}")
        except requests.exceptions.RequestException as e:
            print(f"❌ Attempt {attempt}/{max_retries}: Server not reachable - {e}")
            if attempt < max_retries:
                print(f"   Retrying in {retry_delay} seconds...")
                time.sleep(retry_delay)
    
    return False


def main():
    """Main execution function"""
    print("=" * 70)
    print("ZeitConnect Dummy Data Loader")
    print("=" * 70)
    
    # Get the base URL
    base_url = get_base_url()
    environment = os.getenv('ENVIRONMENT')
    
    print(f"\n🌍 Environment: {environment}")
    print(f"🔗 Base URL: {base_url}")
    
    # Check if server is running
    if not check_server_health(base_url):
        print("\n❌ Server is not running or not reachable!")
        print("\n💡 Troubleshooting:")
        print("   • For local development: Make sure server is running with 'uvicorn main:app'")
        print("   • For production: Check if the deployment is active")
        print("   • You can specify a custom URL: python load_data.py <URL>")
        print("   • Or set ZEITCONNECT_URL environment variable")
        sys.exit(1)
    
    # Wait a moment for server to fully initialize
    print("\n⏳ Waiting 2 seconds for server to fully initialize...")
    time.sleep(2)
    
    # Load the dummy data
    try:
        load_dummy_data(base_url)
    except KeyboardInterrupt:
        print("\n\n⚠️  Data loading interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Error loading data: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()