import subprocess


def ping(ipaddr):
    result = subprocess.run(
        [
            "ping","-n","1","-w","1000",ipaddr
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    return result.returncode == 0
    