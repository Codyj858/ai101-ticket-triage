from tickets import load_tickets
from router import route
import statistics

def fake_predict(ticket):
    if ticket["id"] in (2, 3):
        return "wrong-label"
    else:
        return ticket["true"]
def error_by_group(predict, tickets, key):
    stats = {}
    for ticket in tickets:
        group = ticket[key]
        if group not in stats:
            stats[group] = {"wrong": 0, "total": 0}
        stats[group]["total"] += 1

        y_hat = predict(ticket)
        if y_hat != ticket["category"]:
            stats[group]["wrong"] += 1
    return stats
if __name__ == "__main__":
    test_tickets = load_tickets("test")
    stats_route = error_by_group(route, test_tickets, "channel")
    print(stats_route)
    wrong_web = stats_route["web"]["wrong"]
    total_web = stats_route["web"]["total"]
    wrong_mobile = stats_route["mobile"] ["wrong"]
    total_mobile = stats_route["mobile"]["total"]
    wrong_all = wrong_web + wrong_mobile
    total_all = total_web + total_mobile
    print("overall:", wrong_all, "/", total_all)
    web_counts = []
    mobile_counts = []
    for ticket in test_tickets:
        if ticket["channel"] == "web":
            text_count = len(ticket["text"].split())
            web_counts.append(text_count)
        elif ticket["channel"] == "mobile":
            text_count = len(ticket["text"].split())
            mobile_counts.append(text_count)
    mean_web = sum(web_counts) / len(web_counts)
    mean_mobile = sum(mobile_counts) / len(mobile_counts)
    print("mean words web:", mean_web)
    print("mean words mobile:", mean_mobile)
    std_web = statistics.pstdev(web_counts)
    std_mobile = statistics.pstdev(mobile_counts)
    print("std words web:", std_web)
    print("std words mobile:", std_mobile)
    current_digi_run = 0
    num_tickets_with_digit_run = 0
    num_tickets_with_at_sign = 0
    for ticket in test_tickets:
        current_digi_run = 0
        has_digit_run = False
        for ch in ticket["text"]:
            if ch.isdigit():
                current_digi_run += 1
            else:
                current_digi_run = 0
            if current_digi_run >= 6:
                has_digit_run = True
        if has_digit_run is True:
            num_tickets_with_digit_run += 1
        if "@" in ticket["text"]:
            num_tickets_with_at_sign += 1
    print("digit runs:", num_tickets_with_digit_run, "@ signs:", num_tickets_with_at_sign)