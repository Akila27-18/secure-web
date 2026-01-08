from django.shortcuts import render, redirect
from django.core.mail import send_mail
from .models import AttackLog, BlockedIP, FileChange
import subprocess
from django.shortcuts import redirect
from django.contrib import messages
import os
from django.conf import settings

if settings.ENABLE_FIREWALL:
    # run iptables
    def block_ip(ip_address):
        if os.name == "posix" and os.path.exists("/sbin/iptables"):
            try:
                subprocess.call(
                    ["/sbin/iptables", "-A", "INPUT", "-s", ip_address, "-j", "DROP"],
                    stderr=subprocess.DEVNULL
                )
            except Exception:
                pass  # Ignore firewall errors in cloud
else:
    def block_ip(ip_address):
        pass  # Firewall blocking disabled

def unblock_ip(request, id):
    ip = BlockedIP.objects.get(id=id)

    # Only run iptables on Linux servers that support it
    if os.name == "posix" and os.path.exists("/sbin/iptables"):
        try:
            subprocess.call(
                ["/sbin/iptables", "-D", "INPUT", "-s", ip.ip, "-j", "DROP"],
                stderr=subprocess.DEVNULL
            )
        except Exception:
            pass  # Ignore firewall errors in cloud

    ip.delete()
    messages.success(request, f"IP {ip.ip} unblocked successfully")
    return redirect("/")

def dashboard(request):
    return render(request, 'security/dashboard.html', {
        'attacks': AttackLog.objects.count(),
        'blocked': BlockedIP.objects.count(),
        'files': FileChange.objects.count(),
        'blocked_ips': BlockedIP.objects.all()
    })

# def unblock_ip(request, id):
#     ip = BlockedIP.objects.get(id=id)
#     # Remove from firewall (iptables)
#     subprocess.call(["iptables", "-D", "INPUT", "-s", ip.ip, "-j", "DROP"], stderr=subprocess.DEVNULL)
#     # Send email alert
#     send_mail("IP Unblocked", f"{ip.ip} was unblocked", "admin@local", ["admin@local"])
#     ip.delete()
#     return redirect('/')
