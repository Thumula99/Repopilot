from __future__ import annotations

import html
import streamlit as st
import streamlit.components.v1 as components


def inject_custom_css() -> None:
    """Inject modern Green, Black & Ash theme with 3D effects and animations."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

        :root {
            --bg-obsidian: #090B0A;
            --bg-ash-dark: #111513;
            --bg-ash-card: #161B18;
            --bg-ash-elevated: #1E2521;
            --border-ash: #2A332E;
            --border-green-glow: rgba(34, 197, 94, 0.35);
            --green-primary: #22C55E;
            --green-bright: #34D399;
            --green-deep: #059669;
            --text-primary: #E8EFEA;
            --text-ash: #9CA8A0;
            --text-muted: #6C7870;
        }

        /* Global App Background & Subtle Grid */
        .stApp {
            background-color: var(--bg-obsidian);
            background-image:
                radial-gradient(circle at 15% 10%, rgba(34, 197, 94, 0.08) 0%, transparent 40%),
                radial-gradient(circle at 85% 85%, rgba(16, 185, 129, 0.06) 0%, transparent 45%),
                linear-gradient(rgba(34, 197, 94, 0.025) 1px, transparent 1px),
                linear-gradient(90deg, rgba(34, 197, 94, 0.025) 1px, transparent 1px);
            background-size: 100% 100%, 100% 100%, 42px 42px, 42px 42px;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            color: var(--text-primary);
        }

        /* Keyframe Animations */
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(14px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        @keyframes pulseGreen {
            0%, 100% {
                box-shadow: 0 0 0 0 rgba(34, 197, 94, 0.45);
            }
            50% {
                box-shadow: 0 0 18px 2px rgba(34, 197, 94, 0.25);
            }
        }

        @keyframes shimmerSweep {
            0% {
                transform: translateX(-120%) skewX(-18deg);
            }
            100% {
                transform: translateX(220%) skewX(-18deg);
            }
        }

        /* Main container animation */
        .main .block-container {
            padding-top: 1.5rem;
            padding-bottom: 3rem;
            animation: fadeInUp 0.55s cubic-bezier(0.16, 1, 0.3, 1);
        }

        /* Sidebar Styling */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #0D100E 0%, #121714 100%);
            border-right: 1px solid var(--border-ash);
        }

        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3 {
            color: var(--green-bright) !important;
            letter-spacing: -0.02em;
            font-weight: 700;
        }

        /* 3D Metric Cards */
        .rp-metrics-grid {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 1rem;
            margin: 0.75rem 0 1.5rem 0;
            perspective: 1000px;
        }

        @media (max-width: 768px) {
            .rp-metrics-grid {
                grid-template-columns: 1fr;
            }
        }

        .rp-metric-card {
            position: relative;
            overflow: hidden;
            background: linear-gradient(145deg, rgba(26, 32, 28, 0.92), rgba(15, 19, 17, 0.96));
            border: 1px solid var(--border-ash);
            border-radius: 14px;
            padding: 1.15rem 1.3rem;
            transform-style: preserve-3d;
            transition: transform 0.35s cubic-bezier(0.22, 1, 0.36, 1),
                        border-color 0.35s ease,
                        box-shadow 0.35s ease;
            box-shadow:
                0 10px 25px -10px rgba(0, 0, 0, 0.75),
                inset 0 1px 0 rgba(255, 255, 255, 0.04);
            animation: fadeInUp 0.6s cubic-bezier(0.16, 1, 0.3, 1) backwards;
        }

        .rp-metric-card:nth-child(2) { animation-delay: 0.08s; }
        .rp-metric-card:nth-child(3) { animation-delay: 0.16s; }

        .rp-metric-card::after {
            content: "";
            position: absolute;
            top: 0;
            left: 0;
            width: 45%;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(52, 211, 153, 0.09), transparent);
            transform: translateX(-120%) skewX(-18deg);
            transition: none;
            pointer-events: none;
        }

        .rp-metric-card:hover {
            transform: translateY(-6px) rotateX(4deg) rotateY(-2deg);
            border-color: var(--border-green-glow);
            box-shadow:
                0 18px 35px -12px rgba(0, 0, 0, 0.85),
                0 0 22px -4px rgba(34, 197, 94, 0.22),
                inset 0 1px 0 rgba(52, 211, 153, 0.15);
        }

        .rp-metric-card:hover::after {
            animation: shimmerSweep 0.85s ease forwards;
        }

        .rp-metric-label {
            font-size: 0.75rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: var(--text-ash);
            margin-bottom: 0.35rem;
            display: flex;
            align-items: center;
            gap: 0.45rem;
        }

        .rp-metric-dot {
            width: 7px;
            height: 7px;
            border-radius: 50%;
            background: var(--green-primary);
            box-shadow: 0 0 8px var(--green-primary);
            display: inline-block;
        }

        .rp-metric-value {
            font-size: 1.65rem;
            font-weight: 800;
            color: var(--text-primary);
            letter-spacing: -0.02em;
            line-height: 1.2;
            word-break: break-word;
        }

        .rp-metric-value--green {
            background: linear-gradient(90deg, #E8EFEA 0%, #34D399 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        /* Tabs Styling with 3D Pill Lift */
        .stTabs [data-baseweb="tab-list"] {
            gap: 0.5rem;
            background: rgba(18, 23, 20, 0.85);
            padding: 0.45rem;
            border-radius: 14px;
            border: 1px solid var(--border-ash);
            backdrop-filter: blur(10px);
        }

        .stTabs [data-baseweb="tab"] {
            border-radius: 10px;
            padding: 0.55rem 1.1rem;
            color: var(--text-ash);
            font-weight: 600;
            font-size: 0.9rem;
            transition: all 0.25s cubic-bezier(0.22, 1, 0.36, 1);
            border: 1px solid transparent;
        }

        .stTabs [data-baseweb="tab"]:hover {
            color: var(--text-primary);
            background: rgba(34, 197, 94, 0.08);
            transform: translateY(-1px);
        }

        .stTabs [aria-selected="true"] {
            background: linear-gradient(135deg, rgba(34, 197, 94, 0.2), rgba(5, 150, 105, 0.16)) !important;
            color: var(--green-bright) !important;
            border: 1px solid rgba(34, 197, 94, 0.4) !important;
            box-shadow: 0 4px 14px -4px rgba(34, 197, 94, 0.3);
        }

        .stTabs [data-baseweb="tab-highlight"] {
            display: none;
        }

        /* 3D Buttons */
        .stButton > button {
            background: linear-gradient(180deg, #1F2923 0%, #151B17 100%);
            color: var(--text-primary);
            border: 1px solid var(--border-ash);
            border-radius: 10px;
            font-weight: 600;
            padding: 0.55rem 1.25rem;
            transition: all 0.22s cubic-bezier(0.22, 1, 0.36, 1);
            box-shadow:
                0 4px 0 #0A0D0B,
                0 8px 16px -6px rgba(0, 0, 0, 0.6);
        }

        .stButton > button:hover:not(:disabled) {
            border-color: var(--green-primary);
            color: var(--green-bright);
            transform: translateY(-2px);
            box-shadow:
                0 6px 0 #0A0D0B,
                0 12px 22px -6px rgba(34, 197, 94, 0.28);
        }

        .stButton > button:active:not(:disabled) {
            transform: translateY(2px);
            box-shadow:
                0 2px 0 #0A0D0B,
                0 4px 10px -4px rgba(34, 197, 94, 0.2);
        }

        .stButton > button[kind="primary"] {
            background: linear-gradient(135deg, #22C55E 0%, #059669 100%);
            color: #051009;
            border: 1px solid #34D399;
            font-weight: 700;
            box-shadow:
                0 4px 0 #045E43,
                0 10px 22px -6px rgba(34, 197, 94, 0.45);
        }

        .stButton > button[kind="primary"]:hover:not(:disabled) {
            background: linear-gradient(135deg, #34D399 0%, #10B981 100%);
            color: #041008;
            transform: translateY(-2px);
            box-shadow:
                0 6px 0 #045E43,
                0 14px 28px -6px rgba(52, 211, 153, 0.55);
        }

        /* Inputs & Textareas */
        .stTextInput input,
        .stTextArea textarea,
        .stSelectbox div[data-baseweb="select"] > div {
            background-color: #111613 !important;
            border: 1px solid var(--border-ash) !important;
            border-radius: 10px !important;
            color: var(--text-primary) !important;
            transition: border-color 0.2s ease, box-shadow 0.2s ease;
        }

        .stTextInput input:focus,
        .stTextArea textarea:focus {
            border-color: var(--green-primary) !important;
            box-shadow: 0 0 0 2px rgba(34, 197, 94, 0.18) !important;
        }

        /* Expanders & Code Blocks */
        div[data-testid="stExpander"] {
            background: rgba(18, 23, 20, 0.78);
            border: 1px solid var(--border-ash);
            border-radius: 12px;
            transition: border-color 0.25s ease;
        }

        div[data-testid="stExpander"]:hover {
            border-color: rgba(34, 197, 94, 0.3);
        }

        code, pre {
            font-family: 'JetBrains Mono', monospace !important;
        }

        /* Custom Scrollbar */
        ::-webkit-scrollbar {
            width: 8px;
            height: 8px;
        }
        ::-webkit-scrollbar-track {
            background: #090B0A;
        }
        ::-webkit-scrollbar-thumb {
            background: #2A332E;
            border-radius: 4px;
        }
        ::-webkit-scrollbar-thumb:hover {
            background: #22C55E;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_hero_banner() -> None:
    """Render an interactive 3D wireframe + particle hero banner in Green, Black & Ash."""
    hero_html = """
    <!DOCTYPE html>
    <html>
    <head>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            background: transparent;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            overflow: hidden;
        }
        .hero-wrap {
            position: relative;
            width: 100%;
            height: 158px;
            border-radius: 16px;
            overflow: hidden;
            background: linear-gradient(135deg, #0D110F 0%, #151C18 55%, #0B0F0D 100%);
            border: 1px solid rgba(34, 197, 94, 0.28);
            box-shadow:
                0 18px 40px -15px rgba(0, 0, 0, 0.85),
                0 0 30px -10px rgba(34, 197, 94, 0.18),
                inset 0 1px 0 rgba(255, 255, 255, 0.05);
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0 28px;
            perspective: 1000px;
            transition: transform 0.25s ease-out;
        }
        canvas#bg3d {
            position: absolute;
            inset: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
        }
        .hero-content {
            position: relative;
            z-index: 2;
            max-width: 72%;
        }
        .status-pill {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            padding: 4px 12px;
            border-radius: 999px;
            background: rgba(34, 197, 94, 0.12);
            border: 1px solid rgba(34, 197, 94, 0.35);
            color: #34D399;
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 0.1em;
            text-transform: uppercase;
            margin-bottom: 10px;
        }
        .status-dot {
            width: 7px;
            height: 7px;
            border-radius: 50%;
            background: #22C55E;
            box-shadow: 0 0 10px #22C55E;
            animation: blink 1.8s infinite ease-in-out;
        }
        @keyframes blink {
            0%, 100% { opacity: 1; transform: scale(1); }
            50% { opacity: 0.45; transform: scale(0.8); }
        }
        h1 {
            font-size: 30px;
            font-weight: 800;
            letter-spacing: -0.03em;
            color: #E8EFEA;
            line-height: 1.15;
            margin-bottom: 6px;
        }
        h1 span {
            background: linear-gradient(90deg, #34D399, #22C55E);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        p {
            font-size: 13.5px;
            color: #9CA8A0;
            line-height: 1.45;
        }
        .hero-badge-3d {
            position: relative;
            z-index: 2;
            width: 96px;
            height: 96px;
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 20px;
            background: rgba(20, 26, 22, 0.65);
            border: 1px solid rgba(52, 211, 153, 0.25);
            backdrop-filter: blur(8px);
            box-shadow: 0 12px 24px rgba(0, 0, 0, 0.5);
            transform: rotateY(-12deg) rotateX(8deg);
            transition: transform 0.35s ease;
        }
        .hero-wrap:hover .hero-badge-3d {
            transform: rotateY(0deg) rotateX(0deg) scale(1.05);
        }
        .hero-badge-text {
            font-family: monospace;
            font-size: 11px;
            font-weight: 700;
            color: #34D399;
            text-align: center;
            line-height: 1.3;
        }
    </style>
    </head>
    <body>
        <div class="hero-wrap" id="heroWrap">
            <canvas id="bg3d"></canvas>
            <div class="hero-content">
                <div class="status-pill">
                    <span class="status-dot"></span>
                    Agentic RAG Engine // Online
                </div>
                <h1>Repo<span>Pilot</span></h1>
                <p>3D-accelerated repository intelligence, local vector search, and automated debugging.</p>
            </div>
            <div class="hero-badge-3d">
                <div class="hero-badge-text">RAG<br/>VECTOR<br/>3D UI</div>
            </div>
        </div>

        <script>
            const canvas = document.getElementById('bg3d');
            const ctx = canvas.getContext('2d');
            const wrap = document.getElementById('heroWrap');

            let w, h;
            function resize() {
                w = canvas.width = wrap.clientWidth;
                h = canvas.height = wrap.clientHeight;
            }
            resize();
            window.addEventListener('resize', resize);

            // 3D rotating wireframe cube/octahedron vertices + particles
            const nodes = Array.from({ length: 28 }, () => ({
                x: (Math.random() - 0.5) * 2.2,
                y: (Math.random() - 0.5) * 2.2,
                z: (Math.random() - 0.5) * 2.2,
                vx: (Math.random() - 0.5) * 0.004,
                vy: (Math.random() - 0.5) * 0.004,
                vz: (Math.random() - 0.5) * 0.004,
            }));

            let angleY = 0;
            let angleX = 0.3;

            function project(x, y, z) {
                const cosY = Math.cos(angleY), sinY = Math.sin(angleY);
                const cosX = Math.cos(angleX), sinX = Math.sin(angleX);

                let x1 = x * cosY - z * sinY;
                let z1 = z * cosY + x * sinY;
                let y2 = y * cosX - z1 * sinX;
                let z2 = z1 * cosX + y * sinX;

                const scale = 180 / (3.4 + z2);
                return {
                    sx: w * 0.78 + x1 * scale,
                    sy: h * 0.5 + y2 * scale,
                    scale
                };
            }

            function draw() {
                ctx.clearRect(0, 0, w, h);
                angleY += 0.008;

                const projected = nodes.map(n => {
                    n.x += n.vx; n.y += n.vy; n.z += n.vz;
                    if (Math.abs(n.x) > 1.2) n.vx *= -1;
                    if (Math.abs(n.y) > 1.2) n.vy *= -1;
                    if (Math.abs(n.z) > 1.2) n.vz *= -1;
                    return project(n.x, n.y, n.z);
                });

                for (let i = 0; i < projected.length; i++) {
                    for (let j = i + 1; j < projected.length; j++) {
                        const dx = projected[i].sx - projected[j].sx;
                        const dy = projected[i].sy - projected[j].sy;
                        const dist = Math.hypot(dx, dy);
                        if (dist < 85) {
                            ctx.strokeStyle = `rgba(34, 197, 94, ${0.24 * (1 - dist / 85)})`;
                            ctx.lineWidth = 1;
                            ctx.beginPath();
                            ctx.moveTo(projected[i].sx, projected[i].sy);
                            ctx.lineTo(projected[j].sx, projected[j].sy);
                            ctx.stroke();
                        }
                    }
                }

                for (const p of projected) {
                    ctx.fillStyle = 'rgba(52, 211, 153, 0.75)';
                    ctx.beginPath();
                    ctx.arc(p.sx, p.sy, Math.max(1.4, p.scale * 0.035), 0, Math.PI * 2);
                    ctx.fill();
                }

                requestAnimationFrame(draw);
            }
            draw();
        </script>
    </body>
    </html>
    """
    components.html(hero_html, height=168)


def render_3d_metrics(chunks_count: int, collection_name: str, provider: str) -> None:
    """Render 3D-perspective metric cards in Green, Black & Ash."""
    safe_collection = html.escape(str(collection_name))
    safe_provider = html.escape(str(provider).upper())
    st.markdown(
        f"""
        <div class="rp-metrics-grid">
            <div class="rp-metric-card">
                <div class="rp-metric-label"><span class="rp-metric-dot"></span>Indexed Chunks</div>
                <div class="rp-metric-value rp-metric-value--green">{chunks_count:,}</div>
            </div>
            <div class="rp-metric-card">
                <div class="rp-metric-label"><span class="rp-metric-dot"></span>Collection</div>
                <div class="rp-metric-value">{safe_collection}</div>
            </div>
            <div class="rp-metric-card">
                <div class="rp-metric-label"><span class="rp-metric-dot"></span>LLM Mode</div>
                <div class="rp-metric-value rp-metric-value--green">{safe_provider}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

