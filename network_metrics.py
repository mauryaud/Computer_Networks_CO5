
# Network Performance Metrics

TRACE = [
    (1, 0, 42, 1200),
    (2, 20, 61, 1200),
    (3, 40, 85, 1200),
    (4, 60, None, 1200),
    (5, 80, 119, 1200),
    (6, 100, 146, 1200),
    (7, 120, 158, 1200),
    (8, 140, 190, 1200),
    (9, 160, None, 1200),
    (10, 180, 222, 1200)
]


def metrics(trace):
    got = [
        (s, tx, rx, b)
        for s, tx, rx, b in trace
        if rx is not None
    ]

    loss = (len(trace) - len(got)) * 100 / len(trace)

    delays = [rx - tx for s, tx, rx, b in got]

    avg_delay = sum(delays) / len(delays)

    jitter = sum(
        abs(delays[i] - delays[i - 1])
        for i in range(1, len(delays))
    ) / (len(delays) - 1)

    throughput = (
        sum(b * 8 for s, tx, rx, b in got)
        / (got[-1][2] - got[0][1])
    )

    return loss, avg_delay, jitter, throughput


loss, d, j, thr = metrics(TRACE)

print(f"packet loss {loss:.1f} %")
print(f"average delay {d:.1f} ms, jitter {j:.1f} ms")
print(f"throughput {thr:.1f} kbps")

print(
    "VoIP quality:",
    "acceptable" if d < 150 and j < 30 and loss < 1 else "poor"
)
