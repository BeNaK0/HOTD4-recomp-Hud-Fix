"""Compile the production cabinet writer and force an in-flight save on Windows."""
import os
from pathlib import Path
import subprocess
import tempfile

runtime = Path(__file__).resolve().parents[1] / "source/lindberghrecomp/src/runtime"
source = (runtime / "hle_sega.c").read_text()
store = source[source.index("#define SRAM_SIZE"):source.index("static int g_sysdata_region")]
writer = source[source.index("static int nvram_commit"):source.index("/* The wrappers answer")]
test = r"""
#include <assert.h>
#include <stdlib.h>
#include <pthread.h>
#include "atomic_file.h"
static HANDLE started, resume;
static int calls;
static int test_commit(LgAtomicFile *file) {
    ++calls;
    if (calls == 1 && getenv("BLOCK_FIRST")) {
        SetEvent(started);
        assert(WaitForSingleObject(resume, 5000) == WAIT_OBJECT_0);
    }
    if ((calls <= 3 && getenv("FAIL_FIRST")) || getenv("FAIL_ALL")) {
        lg_atomic_file_abort(file);
        return 0;
    }
    return lg_atomic_file_commit(file);
}
#define lg_atomic_file_commit test_commit
""" + store + writer + r"""
static void update(unsigned char value) {
    pthread_mutex_lock(&g_nvram_mutex);
    memset(g_sram, value, SRAM_SIZE);
    memset(g_eeprom, 255-value, EEPROM_SIZE);
    nvram_save();
    pthread_mutex_unlock(&g_nvram_mutex);
}
int main(void) {
    started=CreateEvent(NULL, TRUE, FALSE, NULL);
    resume=CreateEvent(NULL, TRUE, FALSE, NULL);
    update(1);
    if (getenv("BLOCK_FIRST")) {
        assert(WaitForSingleObject(started,5000)==WAIT_OBJECT_0);
        for(int i=2;i<=200;i++) update(i);
        assert(g_sram[0]==200 && g_eeprom[0]==55);
        SetEvent(resume);
    }
    if (getenv("HOTD4_SYNC_NVRAM")) assert(calls==1);
    return 0; /* atexit must drain even if the worker has not run yet */
}
"""
with tempfile.TemporaryDirectory() as d:
    p = Path(d)
    (p / "test.c").write_text(test)
    subprocess.run(["gcc", "-I", str(runtime), "test.c", "-pthread", "-o", "test.exe"],
                   cwd=p, check=True)
    env = dict(os.environ)
    for name in ("HOTD4_SYNC_NVRAM", "LINDBERGH_NVRAM", "BLOCK_FIRST", "FAIL_FIRST"):
        env.pop(name, None)
    env.pop("FAIL_ALL", None)
    for i, flag in enumerate(["BLOCK_FIRST", "FAIL_FIRST", "HOTD4_SYNC_NVRAM", None, "FAIL_ALL"] * 20):
        path = p / f"save {i}.bin"
        path.write_bytes(b"previous")
        settings = dict(env, LINDBERGH_NVRAM=str(path))
        if flag:
            settings[flag] = "1"
        subprocess.run([str(p / "test.exe")], cwd=p, env=settings, timeout=10, check=True)
        value = 200 if flag == "BLOCK_FIRST" else 1
        expected = b"previous" if flag == "FAIL_ALL" else bytes([value])*262144 + bytes([255-value])*65536
        assert path.read_bytes() == expected, (i, flag, path.stat().st_size, path.read_bytes()[:3])
        assert not list(p.glob("*.tmp.*"))
    print("PASS 100 cabinet saves including blocked storage, retries, sync and immediate exit")
