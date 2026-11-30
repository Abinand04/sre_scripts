import subprocess
import json
import sys

def main():
    checks = [("DiskCheck", check_disks), ("InterfaceCheck", check_interface), ("MemoryCheck", check_memory)]
    failures = 0

    for name, check in checks:
        result = check()
        if result is None:
            print(f"[ERROR] {name} couldn't run")
            failures += 1
        elif result:
            print(f"[FAIL] {name}: {', '.join(result)}") 
            failures += 1
        else:
            print(f"[OK] {name}")
    
    print(f"{len(checks)} checks, {failures} failed")

    if failures > 0:
        sys.exit(1)
    sys.exit(0)






#Run command function

def run(cmd, timeout=10):

    try:
        r = subprocess.run(cmd, capture_output=True, text=True, check=True, timeout=timeout)
        return r.stdout
    except FileNotFoundError:
        print("Command Not Found:", cmd[0])
        return None
    except subprocess.CalledProcessError as e:
        print("Error when command executed:",  e.returncode, e.stderr)
        if e.stdout:
            return e.stdout
        return None
    except subprocess.TimeoutExpired as e:
        print(f"Time out reached before command executed in {timeout} seconds", cmd[0])
        return None
    

#check_disk function

def check_disks(threshold=80):
    disk_info = []
    result = run(["df", "-h", "-x", "squashfs", "-x", "iso9660", "-x", "tmpfs"])
    if result is None:
        return None
    data = result.splitlines()

    for info in data[1:]:
        line = info.split()
        useperc = int(line[4][:-1])
        mount = line[5]
        if useperc >= threshold:
            disk_info.append(f"{mount} at {useperc}%")
    
    return disk_info

#Check Interfaces 

def check_interface():
    interface = []
    out = run(["ip", "-j", "link"])
    if out is None:
        return None
    data = json.loads(out)

    for ifaces in data:
        name = ifaces["ifname"]
        state = ifaces["operstate"]
        if name == "lo":
            continue
        if state != "UP":
            interface.append(f"{name} is {state}")
    
    return interface

def check_memory(min_available=10):
    final = []
    out = run(["free", "-m"])
    if out is None:
        return None
    data = out.splitlines()
    percavail = None
    for line in data[1:]:
        mem = line.split()
        if mem[0] == "Mem:":
            total = int(mem[1])
            available = int(mem[-1])
            percavail = round((available / total) * 100, 1)
    if percavail is None:
        return None
    elif percavail >= min_available:
        return final
    else:
        final.append(f"Only {percavail}% memory available")
        return final





if __name__ == "__main__":
    main()
