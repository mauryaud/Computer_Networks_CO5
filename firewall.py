
# Stateless Firewall Packet Filter

RULES = [
    ("allow", "tcp", 443, None),
    ("allow", "tcp", 22, "10.1."),
    ("deny", "tcp", 22, None),
    ("allow", "udp", 53, None)
]

DEFAULT = "deny"


def decide(proto, port, src):
    for action, p, dport, prefix in RULES:
        if (p == proto and
            (dport is None or dport == port) and
            (prefix is None or src.startswith(prefix))):
            return action
    return DEFAULT


packets = [
    ("tcp", 443, "49.37.2.8"),
    ("tcp", 22, "10.1.4.20"),
    ("tcp", 22, "49.37.2.8"),
    ("udp", 53, "10.1.4.20"),
    ("tcp", 80, "49.37.2.8"),
    ("icmp", None, "49.37.2.8")
]

for pk in packets:
    print(f"{pk[0]:<5} {str(pk[1]):<5} from {pk[2]:<10} -> {decide(*pk)}")
