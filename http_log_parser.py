#Parse HTTP log file for information such as
#1) IP addresses
#2) Paths accessed
#3) 404 error occurences
#4) Most common user-agents

def http_log_parser(your_http_log_file):
    dict_of_ip_addresses = {}
    dict_of_status_codes = {}
    dict_of_404s = {}
    dict_of_user_agents = {}
    with open("http_logs.txt") as file:
        for each_line in file:
            split = each_line.split()
            ip = split[0]
            status_code = split[8]
            user_agent = split[-1]
            if ip in dict_of_ip_addresses:
                dict_of_ip_addresses[ip] += 1
            else:
                dict_of_ip_addresses[ip] = 1
            if status_code in dict_of_status_codes:
                dict_of_status_codes[status_code] += 1
            else:
                dict_of_status_codes[status_code] = 1
            if status_code == "404":
                if "404_counter" in dict_of_404s:    
                    dict_of_404s["404_counter"] += 1
                else:
                    dict_of_404s["404_counter"] = 1
            if user_agent in dict_of_user_agents:
                dict_of_user_agents[user_agent] += 1
            else:
                dict_of_user_agents[user_agent] = 1
    
    return dict_of_404s, dict_of_ip_addresses, dict_of_status_codes, dict_of_user_agents

a, b, c, d = http_log_parser("http_logs.txt")
print(f"IPs {b}")
print(f"Status Codes {c}")
print(f"404s: {a}")
print(f"User Agents: {d}")









#http_log_parser("http_logs.txt")