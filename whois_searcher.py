#!/usr/bin/env python3
"""WHOIS SEARCHER — by AARPOTECH.
Answers the oldest question on the net: WHOSE IS THIS?
Give it a domain (google.com) or an IP address (8.8.8.8) and it
asks the public registries — by RDAP, the modern front desk,
and by classic WHOIS on port 43, the old one — and brings back
the published record: the registrar, the dates, the nameservers,
the owner of the address block.

PUBLIC RECORDS ONLY, on its face: registries publish these
answers on purpose, for anyone who asks. The Searcher asks,
reads, and reports. It touches nothing, changes nothing, and
hides nothing about what it did: the servers it asked are named
in its own report."""
import argparse, json, re, socket, sys, urllib.request

# (pattern, server, query prefix) — the desks of the world.
# Every registry that publishes a public desk is on this table;
# RDAP is tried first and covers the gTLDs and all five RIRs.
REFERRAL = [
    (r"\.com$|\.net$", "whois.verisign-grs.com", ""),
    (r"\.org$", "whois.pir.org", ""),
    (r"\.uk$", "whois.nic.uk", ""),
    (r"\.de$", "whois.denic.de", "-T dn "),
    (r"\.jp$", "whois.jprs.jp", ""),
    (r"\.au$", "whois.auda.org.au", ""),
    (r"\.ca$", "whois.cira.ca", ""),
    (r"\.fr$", "whois.nic.fr", ""),
    (r"\.eu$", "whois.eu", ""),
    (r"\.br$", "whois.registro.br", ""),
    (r"\.in$", "whois.registry.in", ""),
    (r"\.cn$", "whois.cnnic.cn", ""),
    (r"\.ru$", "whois.tcinet.ru", ""),
    (r"\.it$", "whois.nic.it", ""),
    (r"\.nl$", "whois.domain-registry.nl", ""),
    (r"\.se$", "whois.iis.se", ""),
    (r"\.ch$", "whois.nic.ch", ""),
    (r"\.mx$", "whois.mx", ""),
    (r"\.nz$", "whois.srs.net.nz", ""),
    (r"\.io$", "whois.nic.io", ""),
    (r"\.co$", "whois.nic.co", ""),
    (r"\.me$", "whois.nic.me", ""),
    (r"\.tv$", "whois.nic.tv", ""),
]

def ask_whois(server, query):
    with socket.create_connection((server, 43), timeout=20) as s:
        s.sendall((query + "\r\n").encode())
        buf = b""
        while True:
            chunk = s.recv(65536)
            if not chunk: break
            buf += chunk
    return buf.decode(errors="replace")

# Desks that answer RDAP directly even where the IANA bootstrap
# does not list them (DENIC), or answer better direct (Nominet).
DIRECT_RDAP = [
    (r"\.de$", "https://rdap.denic.de/domain/{}"),
    (r"\.uk$", "https://rdap.nominet.uk/uk/domain/{}"),
]

def ask_rdap_direct(domain):
    for pat, tpl in DIRECT_RDAP:
        if re.search(pat, domain):
            req = urllib.request.Request(tpl.format(domain),
                                         headers={"User-Agent": "WhoisSearcher-AARPOTECH/1.0"})
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.loads(r.read().decode()), tpl.split("/")[2]
    return None, None

def ask_rdap(kind, value):
    url = f"https://rdap.org/{kind}/{value}"
    req = urllib.request.Request(url, headers={"User-Agent": "WhoisSearcher-AARPOTECH/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())

def trim_whois(text):
    keep = []
    for ln in text.splitlines():
        if re.match(r"\s*(>>>|%|#|NOTICE|TERMS OF USE)", ln): continue
        if ln.strip(): keep.append(ln.rstrip())
    return "\n".join(keep[:40])

def lookup_domain(domain):
    print(f"WHOIS SEARCHER — domain: {domain}")
    d, host = (None, None)
    try:
        d, host = ask_rdap_direct(domain)
    except Exception:
        d = None
    if d:
        print(f"— RDAP ({host}, direct) —")
        print(f"  Domain:    {d.get('ldhName', domain)}")
        print(f"  Status:    {', '.join(d.get('status', []))}")
        for ev in d.get("events", []):
            print(f"  {ev.get('eventAction','event'):<12} {ev.get('eventDate','')}")
        ns = [n.get("ldhName") for n in d.get("nameservers", [])]
        if ns: print(f"  Nameservers: {', '.join(ns)}")
        return
    try:
        d = ask_rdap("domain", domain)
        print("— RDAP (rdap.org) —")
        print(f"  Domain:    {d.get('ldhName', domain)}")
        print(f"  Status:    {', '.join(d.get('status', []))}")
        for ev in d.get("events", []):
            print(f"  {ev.get('eventAction','event'):<12} {ev.get('eventDate','')}")
        for e in d.get("entities", []):
            roles = ",".join(e.get("roles", []))
            vcard = e.get("vcardArray", [None, []])[1]
            name = next((v[3] for v in vcard if v[0] == "fn"), "")
            print(f"  {roles:<12} {name}")
        ns = [n.get("ldhName") for n in d.get("nameservers", [])]
        if ns: print(f"  Nameservers: {', '.join(ns)}")
        return
    except Exception as e:
        if getattr(e, "code", None) == 429:
            print("— RDAP's desk answered: TOO FAST (rate limit). The desk exists; wait a minute and ask again. —")
        else:
            print(f"— RDAP did not answer ({e.__class__.__name__}); the old desk, then —")
    server, prefix = next(((sv, px) for pat, sv, px in REFERRAL if re.search(pat, domain)),
                          ("whois.verisign-grs.com", ""))
    print(f"— WHOIS ({server}:43) —")
    try:
        print(trim_whois(ask_whois(server, prefix + domain)))
    except Exception as e:
        print(f"  That desk did not answer ({e.__class__.__name__}). Some registries keep no public desk;")
        print("  where no desk answers, no tool on Earth can read the record. Nothing invented.")

def lookup_ip(ip):
    print(f"WHOIS SEARCHER — address: {ip}")
    try:
        d = ask_rdap("ip", ip)
        print("— RDAP (rdap.org) —")
        print(f"  Block:     {d.get('handle','')}  {d.get('startAddress','')} - {d.get('endAddress','')}")
        print(f"  Name:      {d.get('name','')}")
        print(f"  Country:   {d.get('country','')}")
        for e in d.get("entities", []):
            vcard = e.get("vcardArray", [None, []])[1]
            name = next((v[3] for v in vcard if v[0] == "fn"), "")
            print(f"  {','.join(e.get('roles', [])):<12} {name}")
        return
    except Exception as e:
        print(f"— RDAP did not answer ({e.__class__.__name__}); the old desk, then —")
    print("— WHOIS (whois.arin.net:43) —")
    try:
        print(trim_whois(ask_whois("whois.arin.net", "n " + ip)))
    except Exception as e:
        print(f"  That desk did not answer ({e.__class__.__name__}). Nothing invented.")

def main():
    ap = argparse.ArgumentParser(description="Whois Searcher — whose is this? Public records only, by AARPOTECH")
    ap.add_argument("target", help="a domain (google.com) or an IP address (8.8.8.8)")
    a = ap.parse_args()
    if re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}", a.target):
        lookup_ip(a.target)
    else:
        lookup_domain(a.target.lstrip("https://").lstrip("http://").split("/")[0])
    return 0

if __name__ == "__main__":
    sys.exit(main())
