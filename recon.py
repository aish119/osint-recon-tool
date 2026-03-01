import socket
import requests
from config import ABUSEIPDB_KEY

def resolve_target(target):
#take a domain name or ip and resolves it 
#returns the ip as string, or None if failed
#welcome message
    print("\n====== OSINT RECON TOOL ======")
    print(f'Target: {target}')
    
    try:
        socket.inet_aton(target) #check if it's already an IP address
        result = socket.gethostbyaddr(target) #resolve the domain to an IP address
        hostname = result[0]
        print(f'IP Address: {target}')
        print(f'Hostname: {hostname}')
        return target
    except socket.gaierror as e:
        print(f'[ERROR] Could not resolve {target}: {e}')
        return None
    except socket.error:
        ip = socket.gethostbyname(target)
        hostname = socket.getfqdn(target)
        print(f'IP Address: {ip}')
        print(f'Hostname: {hostname}')
        return ip
    
def geolocate_ip(ip):
    #use ipinfo.io to geolocate the IP address
    #returns a dictionary with geolocation data, or None if failed
    url = f'https://ipinfo.io/{ip}/json'
    try:
        response = requests.get(url)
        response.raise_for_status() #check for HTTP errors
        if response.status_code == 200:
            data = response.json() #get the data
            print("\n====== GEOLOCATION INFO ======")
            print(f'IP: {data["ip"]}')
            print(f'Hostname: {data.get("hostname", "N/A")}')
            print(f'City: {data["city"]}')
            print(f'Region: {data["region"]}')
            print(f'Country:{data["country"]}')
            print(f'Location: {data["loc"]}')
            return data
            
        else:
            print(f'[ERROR] Failed to geolocate IP: {response.status_code}')
            return None
    except requests.RequestException as e:
        print(f'[ERROR] Request failed: {e}')
        return None
def check_abuseipdb(ip):
    #check the IP address against AbuseIPDB
    #returns a dictionary with abuse data, or None if failed
    url = f'https://api.abuseipdb.com/api/v2/check?ipAddress={ip}&maxAgeInDays=90'
    headers = {
        'Key': ABUSEIPDB_KEY,
        'Accept': 'application/json'
    }
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status() #check for HTTP errors
        data = response.json() #get the data
       
        print("\n====== ABUSEIPDB INFO ======")
        print(f'Abuse Confidence Score: {data["data"]["abuseConfidenceScore"]}')
        print(f'Total Reports: {data["data"]["totalReports"]}')
        print(f'Last Reported At: {data["data"]["lastReportedAt"]}')
        print(f'Country Code: {data["data"]["countryCode"]}')
            
        score = data["data"]["abuseConfidenceScore"]
        if score == 0:
            verdict = "This IP address has no abuse reports and is considered safe."
        elif score < 25:
            verdict = "This IP address has a low abuse confidence score. It may have some minor issues, but it is generally considered safe."
        elif score < 50:
            verdict = "This IP address has a moderate abuse confidence score. It may have some issues and should be approached with caution."
        else:
            verdict = "This IP address has a high abuse confidence score. It has been reported for abuse multiple times and should be avoided."
        
        print(f'Score Verdict: {verdict}')
        return data
    except requests.RequestException as e:
        print(f'[ERROR] Request ABUSEIPDB failed: {e}')
        return None
#run the function
target = input("Enter target domain or IP address: ")
result = resolve_target(target)
if result:
    geolocate_ip(result)
    check_abuseipdb(result)
else:
    print('\nStage 1 failed. Cannot proceed to Stage 2.')