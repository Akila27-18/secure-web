from django.shortcuts import render, redirect
from django.core.mail import send_mail
from .models import AttackLog, BlockedIP, FileChange
import subprocess

def dashboard(request):
    return render(request, 'security/dashboard.html', {
        'attacks': AttackLog.objects.count(),
        'blocked': BlockedIP.objects.count(),
        'files': FileChange.objects.count(),
        'blocked_ips': BlockedIP.objects.all()
    })

def unblock_ip(request, id):
    ip = BlockedIP.objects.get(id=id)
    # Remove from firewall (iptables)
    subprocess.call(["iptables", "-D", "INPUT", "-s", ip.ip, "-j", "DROP"], stderr=subprocess.DEVNULL)
    # Send email alert
    send_mail("IP Unblocked", f"{ip.ip} was unblocked", "admin@local", ["admin@local"])
    ip.delete()
    return redirect('/')
