/*
  Smart Campus Remote - JavaScript
  Bertugas mengirim request ke Flask saat tombol ditekan dan menampilkan status.
*/

(() => {
  const statusText = document.getElementById('statusText');
  const statusDetail = document.getElementById('statusDetail');
  const buttons = Array.from(document.querySelectorAll('.appBtn'));

  function setStatus(ok, message) {
    // Format status sesuai success/error.
    statusText.textContent = ok ? 'Berhasil' : 'Gagal';
    statusText.style.color = ok ? 'var(--success)' : 'var(--danger)';
    statusDetail.textContent = message || '—';
  }

  async function postOpenApp(appKey) {
    const res = await fetch('/open_app', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ app: appKey })
    });

    // Ambil response JSON untuk status.
    const data = await res.json();
    return data;
  }

  // Hook semua tombol.
  buttons.forEach((btn) => {
    btn.addEventListener('click', async () => {
      const appKey = btn.getAttribute('data-app');
      if (!appKey) return;

      // Hindari double-click.
      buttons.forEach(b => b.disabled = true);
      setStatus(true, `Membuka: ${appKey}...`);

      try {
        const data = await postOpenApp(appKey);
        const ok = data.status === 'success';
        setStatus(ok, data.message);
      } catch (err) {
        // Jika server/connection bermasalah.
        setStatus(false, `Error koneksi: ${err?.message || err}`);
      } finally {
        buttons.forEach(b => b.disabled = false);
      }
    });
  });
})();

