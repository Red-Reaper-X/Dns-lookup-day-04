import dns.resolver
import socket
import json

def txt_lookup(domain):
    try:
        answers = dns.resolver.resolve(domain, 'TXT')
        return [str(r) for r in answers]
    except Exception as e:
        return f"Error: {e}"

def subdomain_discovery(domain, wordlist="subdomains.txt"):
    subdomains = []
    try:
        with open(wordlist, 'r') as f:
            for line in f:
                sub = line.strip()
                try:
                    socket.gethostbyname(f"{sub}.{domain}")
                    subdomains.append(f"{sub}.{domain}")
                except:
                    pass
        return subdomains
    except FileNotFoundError:
        return ["Wordlist file not found."]

def reverse_dns(ip):
    try:
        return socket.gethostbyaddr(ip)[0]
    except Exception as e:
        return f"Error: {e}"

def export_results(data, filename="dns_results.json"):
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)

def main():
    domain = input("Enter Domain: ")
    ip = input("Enter IP for Reverse DNS (leave blank to skip): ").strip()
    wordlist = input("Enter wordlist path for subdomain discovery (leave blank to skip): ").strip()

    results = {}

    # Existing A, MX, NS lookups
    record_types = ["A", "MX", "NS", "TXT"]
    for record in record_types:
        try:
            answers = dns.resolver.resolve(domain, record)
            results[record] = [str(r) for r in answers]
        except Exception as e:
            results[record] = f"Error: {e}"

    # Subdomain discovery
    if wordlist:
        results["Subdomains"] = subdomain_discovery(domain, wordlist)

    # Reverse DNS
    if ip:
        results["ReverseDNS"] = reverse_dns(ip)

    # Export results
    export_results(results)
    print(f"Results exported to dns_results.json")

if __name__ == "__main__":
    main()
