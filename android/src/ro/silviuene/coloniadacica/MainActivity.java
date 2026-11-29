package ro.silviuene.coloniadacica;

import android.app.Activity;
import android.content.Intent;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.view.WindowManager;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.FrameLayout;
import android.widget.LinearLayout;
import android.widget.ProgressBar;
import android.widget.TextView;

import org.json.JSONObject;

import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.Iterator;
import java.util.List;
import java.util.Locale;
import java.util.Map;

/**
 * Colonia Dacica — înveliș Android.
 *
 * Jocul (HTML + three.js) este inclus în APK (assets/game) și rulează offline.
 * La fiecare pornire aplicația citește game/manifest.json din depozitul GitHub,
 * descarcă doar fișierele modificate (verificate prin SHA-256) în memoria internă
 * și servește jocul din acea copie. Salvările (localStorage) rămân neatinse,
 * fiindcă originea paginii este mereu https://colonia.dacica/.
 */
public class MainActivity extends Activity {

    private static final String HOST = "colonia.dacica";
    private static final String START_URL = "https://" + HOST + "/index.html";
    private static final String REMOTE =
            "https://raw.githubusercontent.com/rededmond19/ColoniaDacica/main/game/";
    private static final int MANIFEST_TIMEOUT_MS = 6000;
    private static final int FILE_TIMEOUT_MS = 30000;

    private WebView web;
    private LinearLayout splash;
    private TextView status;
    private ProgressBar bar;
    private File gameDir;
    private File stageDir;
    private File manifestFile;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);

        gameDir = new File(getFilesDir(), "game");
        stageDir = new File(getFilesDir(), "stage");
        manifestFile = new File(getFilesDir(), "manifest.json");

        FrameLayout root = new FrameLayout(this);
        root.setBackgroundColor(Color.BLACK);

        web = new WebView(this);
        web.setBackgroundColor(Color.BLACK);
        web.setVisibility(View.INVISIBLE);
        root.addView(web, new FrameLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));

        splash = new LinearLayout(this);
        splash.setOrientation(LinearLayout.VERTICAL);
        splash.setGravity(Gravity.CENTER);
        splash.setBackgroundColor(Color.rgb(24, 16, 12));
        int pad = dp(32);
        splash.setPadding(pad, pad, pad, pad);

        TextView title = new TextView(this);
        title.setText("COLONIA DACICA");
        title.setTextColor(Color.rgb(226, 190, 110));
        title.setTextSize(26);
        title.setLetterSpacing(0.12f);
        title.setGravity(Gravity.CENTER);
        splash.addView(title);

        status = new TextView(this);
        status.setText("Se caută actualizări…");
        status.setTextColor(Color.rgb(200, 185, 160));
        status.setTextSize(14);
        status.setGravity(Gravity.CENTER);
        status.setPadding(0, dp(18), 0, dp(10));
        splash.addView(status);

        bar = new ProgressBar(this, null, android.R.attr.progressBarStyleHorizontal);
        bar.setIndeterminate(true);
        splash.addView(bar, new LinearLayout.LayoutParams(dp(240), ViewGroup.LayoutParams.WRAP_CONTENT));

        root.addView(splash, new FrameLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
        setContentView(root);

        setupWebView();
        immersive();

        Thread t = new Thread(new Runnable() {
            @Override
            public void run() {
                boot();
            }
        }, "updater");
        t.setDaemon(true);
        t.start();
    }

    // ---------------------------------------------------------------- WebView

    private void setupWebView() {
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setDatabaseEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setCacheMode(WebSettings.LOAD_DEFAULT);
        s.setUseWideViewPort(true);
        s.setLoadWithOverviewMode(true);
        s.setSupportZoom(false);
        s.setBuiltInZoomControls(false);
        s.setTextZoom(100);
        web.setOverScrollMode(View.OVER_SCROLL_NEVER);
        web.setVerticalScrollBarEnabled(false);
        web.setHorizontalScrollBarEnabled(false);
        web.setWebChromeClient(new WebChromeClient());
        web.setWebViewClient(new WebViewClient() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                Uri u = request.getUrl();
                if (!HOST.equals(u.getHost())) {
                    return null;
                }
                return serve(u.getPath());
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                Uri u = request.getUrl();
                if (HOST.equals(u.getHost())) {
                    return false;
                }
                try {
                    startActivity(new Intent(Intent.ACTION_VIEW, u));
                } catch (Exception ignored) {
                    // niciun browser disponibil
                }
                return true;
            }
        });
    }

    private WebResourceResponse serve(String path) {
        Map<String, String> headers = new HashMap<String, String>();
        headers.put("Cache-Control", "no-store");
        headers.put("Access-Control-Allow-Origin", "*");
        if (path == null || path.length() <= 1) {
            path = "/index.html";
        }
        String rel = path.substring(1);
        if (rel.contains("..")) {
            return notFound(headers);
        }
        try {
            InputStream in;
            File f = new File(gameDir, rel);
            if (f.isFile()) {
                in = new FileInputStream(f);
            } else {
                in = getAssets().open("game/" + rel);
            }
            String mime = mime(rel);
            String enc = (mime.startsWith("text/") || mime.equals("application/json")
                    || mime.equals("application/javascript")) ? "utf-8" : null;
            WebResourceResponse r = new WebResourceResponse(mime, enc, in);
            r.setResponseHeaders(headers);
            return r;
        } catch (IOException e) {
            return notFound(headers);
        }
    }

    private static WebResourceResponse notFound(Map<String, String> headers) {
        return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", headers,
                new ByteArrayInputStream(new byte[0]));
    }

    private static String mime(String p) {
        String s = p.toLowerCase(Locale.ROOT);
        if (s.endsWith(".html")) return "text/html";
        if (s.endsWith(".js")) return "application/javascript";
        if (s.endsWith(".json")) return "application/json";
        if (s.endsWith(".css")) return "text/css";
        if (s.endsWith(".jpg") || s.endsWith(".jpeg")) return "image/jpeg";
        if (s.endsWith(".png")) return "image/png";
        if (s.endsWith(".webp")) return "image/webp";
        if (s.endsWith(".svg")) return "image/svg+xml";
        if (s.endsWith(".glb")) return "model/gltf-binary";
        if (s.endsWith(".gltf")) return "model/gltf+json";
        if (s.endsWith(".mp3")) return "audio/mpeg";
        if (s.endsWith(".ogg")) return "audio/ogg";
        if (s.endsWith(".wav")) return "audio/wav";
        if (s.endsWith(".woff2")) return "font/woff2";
        if (s.endsWith(".woff")) return "font/woff";
        if (s.endsWith(".ttf")) return "font/ttf";
        if (s.endsWith(".txt")) return "text/plain";
        return "application/octet-stream";
    }

    // ---------------------------------------------------------------- updater

    private void boot() {
        try {
            update();
        } catch (Exception e) {
            // fără rețea sau actualizare eșuată: pornește versiunea existentă
        }
        deleteRecursive(stageDir);
        runOnUiThread(new Runnable() {
            @Override
            public void run() {
                web.loadUrl(START_URL);
                web.setVisibility(View.VISIBLE);
                splash.setVisibility(View.GONE);
            }
        });
    }

    private void update() throws Exception {
        JSONObject bundled = new JSONObject(new String(readAll(getAssets().open("game/manifest.json")),
                StandardCharsets.UTF_8));
        JSONObject local = null;
        if (manifestFile.isFile()) {
            try {
                local = new JSONObject(new String(readAll(new FileInputStream(manifestFile)),
                        StandardCharsets.UTF_8));
            } catch (Exception e) {
                local = null;
            }
        }
        // APK mai nou decât copia descărcată (sau copie coruptă): revino la fișierele din APK
        if (local == null || local.optLong("version") < bundled.optLong("version")) {
            deleteRecursive(gameDir);
            manifestFile.delete();
            local = bundled;
        }

        JSONObject remote = new JSONObject(new String(
                http(REMOTE + "manifest.json?t=" + System.currentTimeMillis(), MANIFEST_TIMEOUT_MS, null),
                StandardCharsets.UTF_8));
        if (remote.optLong("version") <= local.optLong("version")) {
            return;
        }
        JSONObject rf = remote.getJSONObject("files");
        JSONObject lf = local.optJSONObject("files");
        if (lf == null) {
            lf = new JSONObject();
        }
        final List<String> todo = new ArrayList<String>();
        for (Iterator<String> it = rf.keys(); it.hasNext(); ) {
            String k = it.next();
            if (k.contains("..") || k.startsWith("/")) {
                continue;
            }
            if (!rf.getString(k).equals(lf.optString(k, ""))) {
                todo.add(k);
            }
        }

        deleteRecursive(stageDir);
        final int n = todo.size();
        for (int i = 0; i < n; i++) {
            final int done = i;
            runOnUiThread(new Runnable() {
                @Override
                public void run() {
                    bar.setIndeterminate(false);
                    bar.setMax(n);
                    bar.setProgress(done);
                    status.setText("Se descarcă actualizarea… " + (done + 1) + " / " + n);
                }
            });
            String k = todo.get(i);
            File out = new File(stageDir, k);
            File parent = out.getParentFile();
            if (parent != null && !parent.isDirectory() && !parent.mkdirs()) {
                throw new IOException("mkdir " + parent);
            }
            String sha = http(REMOTE + encodePath(k) + "?v=" + remote.optLong("version"), FILE_TIMEOUT_MS, out) == null
                    ? sha256(out) : "";
            if (!sha.equalsIgnoreCase(rf.getString(k))) {
                throw new IOException("sha " + k);
            }
        }

        // toate fișierele sunt descărcate și verificate: promovează-le
        for (String k : todo) {
            File src = new File(stageDir, k);
            File dst = new File(gameDir, k);
            File parent = dst.getParentFile();
            if (parent != null && !parent.isDirectory() && !parent.mkdirs()) {
                throw new IOException("mkdir " + parent);
            }
            if (dst.exists() && !dst.delete()) {
                throw new IOException("delete " + dst);
            }
            if (!src.renameTo(dst)) {
                copy(src, dst);
            }
        }
        File tmp = new File(getFilesDir(), "manifest.json.tmp");
        FileOutputStream fo = new FileOutputStream(tmp);
        try {
            fo.write(remote.toString().getBytes(StandardCharsets.UTF_8));
            fo.getFD().sync();
        } finally {
            fo.close();
        }
        if (manifestFile.exists() && !manifestFile.delete()) {
            throw new IOException("manifest");
        }
        if (!tmp.renameTo(manifestFile)) {
            throw new IOException("manifest");
        }
        runOnUiThread(new Runnable() {
            @Override
            public void run() {
                web.clearCache(true);
            }
        });
    }

    /** Descarcă un URL. Dacă {@code toFile} este null întoarce conținutul; altfel scrie în fișier și întoarce null. */
    private static byte[] http(String url, int timeoutMs, File toFile) throws IOException {
        HttpURLConnection c = (HttpURLConnection) new URL(url).openConnection();
        c.setConnectTimeout(timeoutMs);
        c.setReadTimeout(timeoutMs);
        c.setUseCaches(false);
        c.setRequestProperty("Cache-Control", "no-cache");
        try {
            int code = c.getResponseCode();
            if (code != 200) {
                throw new IOException("HTTP " + code);
            }
            InputStream in = c.getInputStream();
            try {
                if (toFile == null) {
                    return readAll(in);
                }
                OutputStream out = new FileOutputStream(toFile);
                try {
                    pump(in, out);
                } finally {
                    out.close();
                }
                return null;
            } finally {
                in.close();
            }
        } finally {
            c.disconnect();
        }
    }

    private static String encodePath(String p) {
        String[] parts = p.split("/");
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < parts.length; i++) {
            if (i > 0) {
                sb.append('/');
            }
            sb.append(Uri.encode(parts[i]));
        }
        return sb.toString();
    }

    private static byte[] readAll(InputStream in) throws IOException {
        try {
            ByteArrayOutputStream bo = new ByteArrayOutputStream();
            pump(in, bo);
            return bo.toByteArray();
        } finally {
            in.close();
        }
    }

    private static void pump(InputStream in, OutputStream out) throws IOException {
        byte[] buf = new byte[65536];
        int r;
        while ((r = in.read(buf)) > 0) {
            out.write(buf, 0, r);
        }
    }

    private static void copy(File src, File dst) throws IOException {
        InputStream in = new FileInputStream(src);
        try {
            OutputStream out = new FileOutputStream(dst);
            try {
                pump(in, out);
            } finally {
                out.close();
            }
        } finally {
            in.close();
        }
    }

    private static String sha256(File f) throws Exception {
        MessageDigest md = MessageDigest.getInstance("SHA-256");
        InputStream in = new FileInputStream(f);
        try {
            byte[] buf = new byte[65536];
            int r;
            while ((r = in.read(buf)) > 0) {
                md.update(buf, 0, r);
            }
        } finally {
            in.close();
        }
        StringBuilder sb = new StringBuilder();
        for (byte b : md.digest()) {
            sb.append(String.format(Locale.ROOT, "%02x", b));
        }
        return sb.toString();
    }

    private static void deleteRecursive(File f) {
        if (f == null || !f.exists()) {
            return;
        }
        File[] kids = f.listFiles();
        if (kids != null) {
            for (File k : kids) {
                deleteRecursive(k);
            }
        }
        f.delete();
    }

    // ---------------------------------------------------------------- sistem

    private int dp(int v) {
        return Math.round(v * getResources().getDisplayMetrics().density);
    }

    @SuppressWarnings("deprecation")
    private void immersive() {
        if (Build.VERSION.SDK_INT >= 28) {
            WindowManager.LayoutParams lp = getWindow().getAttributes();
            lp.layoutInDisplayCutoutMode = WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
            getWindow().setAttributes(lp);
        }
        getWindow().getDecorView().setSystemUiVisibility(
                View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
                        | View.SYSTEM_UI_FLAG_FULLSCREEN
                        | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
                        | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
                        | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN
                        | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
    }

    @Override
    public void onWindowFocusChanged(boolean hasFocus) {
        super.onWindowFocusChanged(hasFocus);
        if (hasFocus) {
            immersive();
        }
    }

    @Override
    protected void onPause() {
        super.onPause();
        web.onPause();
    }

    @Override
    protected void onResume() {
        super.onResume();
        web.onResume();
        immersive();
    }

    @Override
    @SuppressWarnings("deprecation")
    public void onBackPressed() {
        moveTaskToBack(true);
    }

    @Override
    protected void onDestroy() {
        web.destroy();
        super.onDestroy();
    }
}
