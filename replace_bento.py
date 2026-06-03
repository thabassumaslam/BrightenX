import sys

def main():
    with open('salman.html', 'r', encoding='utf-8') as f:
        lines = f.readlines()

    # Find boundaries for CSS
    css_start = -1
    css_end = -1
    for i, line in enumerate(lines):
        if '/* --- GRID LAYOUT (GlassFlow 4-column layout) --- */' in line:
            css_start = i
        if '/* =========================================' in line and '8. TESTIMONIALS SECTION' in lines[i+1]:
            css_end = i
            break
            
    # Find boundaries for HTML
    html_start = -1
    html_end = -1
    for i, line in enumerate(lines):
        if '<div class="glass-bento-grid">' in line:
            html_start = i
            break
            
    if html_start != -1:
        # Find the matching closing div
        indent = len(lines[html_start]) - len(lines[html_start].lstrip())
        for i in range(html_start + 1, len(lines)):
            if lines[i].strip() == '</div>' and len(lines[i]) - len(lines[i].lstrip()) == indent:
                html_end = i
                break
                
    # New blocks
    css_insert = """        /* --- NEW BENTO GRID LAYOUT --- */
        .bento-grid {
            display: grid;
            grid-template-columns: 1fr 1fr 0.8fr 0.6fr;
            grid-auto-rows: 110px;
            gap: 1.25rem;
            max-width: 1200px;
            width: 100%;
            margin: 0 auto;
        }

        /* Base Card Styling */
        .bento-card {
            position: relative;
            background: linear-gradient(145deg, rgba(20, 5, 5, 0.8) 0%, rgba(8, 2, 2, 0.95) 100%);
            border: 1px solid rgba(230, 57, 70, 0.15);
            box-shadow: inset 0 1px 0 0 rgba(255, 255, 255, 0.05), 0 10px 30px rgba(0, 0, 0, 0.5);
            border-radius: 24px;
            overflow: hidden;
            display: flex;
            flex-direction: column;
            transition: all 0.5s cubic-bezier(0.2, 0.8, 0.2, 1);
        }

        /* Ultra-fine Noise Texture Overlay */
        .bento-card::before {
            content: "";
            position: absolute;
            inset: 0;
            opacity: 0.1;
            mix-blend-mode: overlay;
            pointer-events: none;
            background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 200 200' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noiseFilter'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noiseFilter)'/%3E%3C/svg%3E");
            z-index: 20;
        }

        /* Hover Effects */
        .bento-card:hover {
            transform: translateY(-4px);
            border-color: rgba(230, 57, 70, 0.4);
            box-shadow: inset 0 1px 0 0 rgba(255, 255, 255, 0.1), 0 20px 40px rgba(0, 0, 0, 0.8), 0 0 20px rgba(230, 57, 70, 0.3);
        }

        /* Specific Grid Placements */
        .card-top-left {
            grid-column: 1;
            grid-row: 1 / span 2;
        }

        .card-alerts {
            grid-column: 2;
            grid-row: 1 / span 2;
        }

        .card-expertise {
            grid-column: 3;
            grid-row: 1;
        }

        .card-customers {
            grid-column: 3;
            grid-row: 2;
        }

        .card-team {
            grid-column: 1;
            grid-row: 3 / span 3;
        }

        .card-hero {
            grid-column: 2 / span 2;
            grid-row: 3 / span 3;
        }

        .card-analytics {
            grid-column: 4;
            grid-row: 1 / span 5;
        }

        /* Typography */
        .bento-card h2 {
            font-family: 'Playfair Display', serif;
            font-size: 1.8rem;
            font-weight: 500;
            line-height: 1.1;
            margin-bottom: 0.5rem;
            color: #ffffff;
            text-shadow: 0 4px 20px rgba(0, 0, 0, 0.9), 0 1px 3px rgba(0, 0, 0, 0.8);
        }

        .bento-card h2 i {
            font-style: italic;
            font-weight: 600;
            color: #e63946;
            text-shadow: 0 0 15px rgba(230, 57, 70, 0.6), 0 4px 20px rgba(0, 0, 0, 0.9);
            padding-right: 4px;
        }

        .bento-card p {
            font-size: 0.95rem;
            color: #d8caca;
            line-height: 1.5;
            font-weight: 400;
            margin-top: 0.5rem;
            max-width: 90%;
            text-shadow: 0 2px 10px rgba(0, 0, 0, 0.9);
        }

        /* Text Container */
        .text-container {
            padding: 2rem;
            position: relative;
            z-index: 10;
        }

        /* Pill Card Typography */
        .pill-card {
            border-radius: 100px;
            padding: 1rem 2rem;
            justify-content: center;
        }

        .pill-card h2 {
            font-size: 2.2rem;
            background: linear-gradient(180deg, #ffffff 0%, #ffb3b8 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 0;
            text-shadow: none;
        }

        .pill-card p {
            font-size: 0.85rem;
            margin-top: 0.2rem;
            color: #d4c4c4;
            text-shadow: none;
        }

        /* --- THE MAGIC: 90% BLEED BLENDED MEDIA --- */
        .dominant-media-wrapper {
            position: absolute;
            bottom: 0;
            left: 0;
            right: 0;
            width: 100%;
            height: 100%;
            z-index: 1;
            overflow: hidden;
            pointer-events: none;
        }

        .dominant-media {
            width: 100%;
            height: 100%;
            object-fit: cover;
            object-position: center;
            transition: transform 0.6s cubic-bezier(0.2, 0.8, 0.2, 1);
            -webkit-mask-image: linear-gradient(to bottom, transparent 0%, transparent 10%, rgba(0, 0, 0, 0.5) 25%, black 40%, black 100%);
            mask-image: linear-gradient(to bottom, transparent 0%, transparent 10%, rgba(0, 0, 0, 0.5) 25%, black 40%, black 100%);
        }

        /* Subtle interactive zoom on hover */
        .bento-card:hover .dominant-media {
            transform: scale(1.08);
        }

        /* Responsive Design */
        @media (max-width: 1024px) {
            .bento-grid {
                grid-template-columns: 1fr 1fr;
                grid-auto-rows: minmax(150px, auto);
            }

            .card-top-left,
            .card-alerts,
            .card-team,
            .card-hero,
            .card-analytics {
                grid-column: span 1;
                grid-row: span 2;
            }

            .card-hero {
                grid-column: span 2;
            }

            .card-expertise,
            .card-customers {
                grid-column: span 1;
                grid-row: span 1;
            }
        }

        @media (max-width: 640px) {
            .bento-grid {
                grid-template-columns: 1fr;
            }

            .bento-card {
                grid-column: 1 !important;
                grid-row: auto !important;
                min-height: 250px;
            }

            .pill-card {
                min-height: 120px;
            }

            .text-container {
                padding: 1.5rem;
                height: auto;
            }

            .bento-card h2 {
                font-size: 1.6rem;
            }
        }
"""
    
    html_insert = """            <div class="bento-grid" style="margin-top: 40px; margin-bottom: 20px;">
                <div class="bento-card card-top-left">
                    <div class="dominant-media-wrapper">
                        <img src="./BENTO1.png" alt="Animated Holographic Globe" class="dominant-media">
                    </div>
                    <div class="text-container">
                        <h2><i>Spatial</i> Mapping</h2>
                        <p>Real-time 2D & 3D geospatial visualizations.</p>
                    </div>
                </div>

                <div class="bento-card card-alerts">
                    <div class="dominant-media-wrapper">
                        <img src="./B6.png" alt="Animated Floating Data Panels" class="dominant-media">
                    </div>
                    <div class="text-container">
                        <h2><i>Team</i> Sync</h2>
                        <p>Unified project and workflow management.</p>
                    </div>
                </div>

                <div class="bento-card pill-card card-expertise">
                    <h2><span class="counter" data-target="14">0</span>+</h2>
                    <p>Years of Expertise</p>
                </div>

                <div class="bento-card pill-card card-customers">
                    <h2><span class="counter" data-target="100">0</span>+</h2>
                    <p>Customers</p>
                </div>

                <div class="bento-card card-team">
                    <div class="dominant-media-wrapper">
                        <img src="./B41.png" alt="Animated Radar Scanner" class="dominant-media">
                    </div>
                    <div class="text-container">
                        <h2><i>Live</i> Alerts</h2>
                        <p>Instant notifications for critical changes.</p>
                    </div>
                </div>

                <div class="bento-card card-hero">
                    <div class="dominant-media-wrapper">
                        <img src="./B3.png" alt="Animated AI Neural Sphere" class="dominant-media">
                    </div>
                    <div class="text-container">
                        <h2><i>AI</i> Intelligence</h2>
                        <p>Turn complex spatial data into actionable insights.</p>
                    </div>
                </div>

                <div class="bento-card card-analytics">
                    <div class="dominant-media-wrapper">
                        <img src="./B5.png" alt="Animated 3D Cylindrical Data Bars" class="dominant-media">
                    </div>
                    <div class="text-container">
                        <h2><i>Deep</i> Analytics</h2>
                        <p>Automated reports for smarter operational decisions.</p>
                    </div>
                </div>
            </div>
"""

    script_insert = """
        <script>
            document.addEventListener("DOMContentLoaded", () => {
                const counters = document.querySelectorAll('.counter');
                const easeOutExpo = t => t === 1 ? 1 : 1 - Math.pow(2, -10 * t);

                const observer = new IntersectionObserver((entries, obs) => {
                    entries.forEach(entry => {
                        if (entry.isIntersecting) {
                            const el = entry.target;
                            const target = parseInt(el.getAttribute('data-target'));
                            let start = null;
                            const step = timestamp => {
                                if (!start) start = timestamp;
                                const progress = Math.min((timestamp - start) / 2000, 1);
                                el.innerText = Math.floor(target * easeOutExpo(progress));
                                if (progress < 1) window.requestAnimationFrame(step);
                                else el.innerText = target;
                            };
                            window.requestAnimationFrame(step);
                            obs.unobserve(el);
                        }
                    });
                }, { threshold: 0.1 });

                counters.forEach(c => observer.observe(c));
            });
        </script>
"""

    if css_start != -1 and css_end != -1 and html_start != -1 and html_end != -1:
        print(f"Replacing CSS from {css_start} to {css_end}")
        new_lines = lines[:css_start] + [css_insert + "\n"] + lines[css_end:]
        
        # update html bounds because of CSS replacement
        html_start += len(new_lines) - len(lines)
        html_end += len(new_lines) - len(lines)
        
        print(f"Replacing HTML from {html_start} to {html_end}")
        new_lines = new_lines[:html_start] + [html_insert + "\n"] + new_lines[html_end+1:]
        
        # Insert script just before </body>
        body_end = -1
        for i, line in enumerate(new_lines):
            if '</body>' in line:
                body_end = i
                break
        
        if body_end != -1:
            print(f"Inserting Script before </body> at {body_end}")
            new_lines = new_lines[:body_end] + [script_insert + "\n"] + new_lines[body_end:]
        else:
            print("Could not find </body> to append script")
            
        with open('salman.html', 'w', encoding='utf-8') as f:
            f.writelines(new_lines)
            
        print("Done replacing.")
    else:
        print("Failed to find boundaries:")
        print("css_start:", css_start)
        print("css_end:", css_end)
        print("html_start:", html_start)
        print("html_end:", html_end)

if __name__ == '__main__':
    main()
