// Archi Studio timer (Cloudflare Worker "archistudio-timer", live since 30 Dec 2026). GitHub's own schedule is late or skipped, so this starts the "autopost" workflow on time.
// Cron trigger (UTC): 2,17,32,47 3-4,7-10,12-15 * * *   = around 9:00, 13:00, 15:15, 18:00 and 20:00 India time, with retries
// Secret: GH_TOKEN, a fine-grained GitHub token for this one repository with only "Actions: read and write" (90 days: renew before the end of March 2027).
// Starting it too often is harmless: autopost posts only what is due and never the same reel twice.
export default {
  async scheduled(event, env) {
    const r = await fetch('https://api.github.com/repos/sunil264000/archistudio-media/actions/workflows/autopost.yml/dispatches', {
      method: 'POST', body: JSON.stringify({ ref: 'main', inputs: { mode: 'post' } }),
      headers: { Authorization: `Bearer ${env.GH_TOKEN}`, Accept: 'application/vnd.github+json', 'User-Agent': 'archistudio-timer', 'Content-Type': 'application/json' }
    });
    if (!r.ok) throw new Error(`GitHub said ${r.status}: ${(await r.text()).slice(0, 200)}`);
  },
  fetch: () => new Response('timer')
};
