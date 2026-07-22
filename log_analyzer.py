log_file = "server.log"

failed_login = 0
successful_login = 0
out_of_memory = 0
disk_warning = 0
sudo_count = 0


with open(log_file, "r") as file:
    for line in file:

        if "Failed password" in line:
            failed_login += 1

        if "Accepted password" in line:
            successful_login += 1

        if "Out of memory" in line:
            out_of_memory += 1

        if "Disk almost full" in line:
            disk_warning += 1

        if "sudo" in line:
            sudo_count += 1


print("\n========== Linux Log Report ==========")
print(f"Failed SSH Logins : {failed_login}")
print(f"Successful Logins : {successful_login}")
print(f"Out of Memory     : {out_of_memory}")
print(f"Disk Warnings     : {disk_warning}")
print(f"Sudo Commands     : {sudo_count}")
