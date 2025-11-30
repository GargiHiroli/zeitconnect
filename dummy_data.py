"""
Dummy data loader for ZeitConnect
Run this script to populate the database with sample data for testing and development
"""

from datetime import datetime, timedelta
import random

# Sample news sources
DUMMY_SOURCES = [
    {
        "name": "TechCrunch",
        "type": "rss",
        "url": "https://techcrunch.com/feed/",
        "active": True
    },
    {
        "name": "The Verge",
        "type": "rss",
        "url": "https://www.theverge.com/rss/index.xml",
        "active": True
    },
    {
        "name": "Reuters Technology",
        "type": "api",
        "url": "https://api.reuters.com/technology",
        "active": True
    },
    {
        "name": "BBC News - Technology",
        "type": "rss",
        "url": "https://feeds.bbci.co.uk/news/technology/rss.xml",
        "active": True
    },
    {
        "name": "MIT Technology Review",
        "type": "publisher",
        "url": "https://www.technologyreview.com/feed/",
        "active": False
    }
]

# Sample articles with realistic content
DUMMY_ARTICLES = [
    {
        "title": "OpenAI Announces GPT-5 with Revolutionary Multimodal Capabilities",
        "content": """OpenAI has unveiled GPT-5, their latest language model that represents a significant leap forward in artificial intelligence capabilities. The new model demonstrates unprecedented abilities in understanding and generating content across text, images, audio, and video simultaneously.

Key improvements include a 10x increase in context window size, allowing the model to process entire books or lengthy codebases in a single pass. The training data has been expanded to include real-time web information up to the present day, addressing one of the major limitations of previous models.

Performance benchmarks show GPT-5 achieving 98% accuracy on complex reasoning tasks, surpassing human expert performance in several domains including medical diagnosis, legal analysis, and scientific research. The model also demonstrates significantly improved mathematical reasoning and coding abilities.

OpenAI CEO Sam Altman stated, "GPT-5 represents our vision of AI as a collaborative partner rather than just a tool. It understands context, nuance, and can engage in truly meaningful dialogue." The company plans a staged rollout starting with enterprise customers in Q1 2026, followed by a public release later in the year.

Concerns about AI safety and alignment have been addressed through enhanced constitutional AI training and new oversight mechanisms. The model includes built-in fact-checking capabilities and transparent confidence scoring for all outputs.""",
        "url": "https://techcrunch.com/2025/11/15/openai-gpt5-announcement",
        "published_at": datetime.now() - timedelta(days=2)
    },
    {
        "title": "Quantum Computing Breakthrough: IBM Achieves Error Correction Milestone",
        "content": """IBM Research has announced a major breakthrough in quantum computing, successfully demonstrating practical quantum error correction at scale. The achievement brings quantum computers significantly closer to real-world applications in drug discovery, materials science, and cryptography.

The IBM Quantum System Two achieved a logical error rate of less than 0.01%, maintaining quantum coherence for over 10 seconds—a hundred-fold improvement over previous systems. This was accomplished using a novel surface code implementation across 1,000 physical qubits synthesized into 100 logical qubits.

Dr. Jay Gambetta, IBM's VP of Quantum Computing, explained: "Error correction has been the holy grail of quantum computing. This breakthrough means we can now perform calculations that would take classical computers billions of years, with reliability approaching classical systems."

The system has already been used to model protein folding mechanisms, yielding insights that could accelerate drug development. Pharmaceutical companies including Pfizer and Moderna have signed early access agreements to explore quantum-accelerated molecular simulations.

Industry analysts predict this could trigger a quantum computing revolution within the next three years, with applications extending to financial modeling, climate simulation, and artificial intelligence training. However, experts caution that widespread commercial deployment remains 5-10 years away.""",
        "url": "https://techcrunch.com/2025/11/14/ibm-quantum-error-correction",
        "published_at": datetime.now() - timedelta(days=3)
    },
    {
        "title": "Apple Vision Pro 2 Leaked: Lighter Design and Neural Interface Hints",
        "content": """Leaked documents from Apple's supply chain suggest the Vision Pro 2 will feature significant hardware improvements, including a 40% weight reduction and preliminary neural interface capabilities. The next-generation mixed reality headset is expected to launch in Fall 2026.

Key upgrades include micro-LED displays with 8K resolution per eye, eliminating screen door effects entirely. The processing unit will utilize Apple's upcoming M4 chip with dedicated neural processing cores for real-time environment understanding and avatar generation.

Most intriguingly, the headset reportedly includes experimental EMG sensors capable of detecting nerve signals from eye movements and facial expressions. While not a full brain-computer interface, this technology could enable control through thought-directed attention—simply looking at an object with intent would trigger actions.

Battery life extends to 4-5 hours of continuous use, addressing one of the original Vision Pro's primary criticisms. The device will also support wireless charging and hot-swappable battery packs for extended sessions.

Pricing remains a contentious issue, with conflicting reports suggesting either a premium tier at $3,999 or a more accessible model at $2,499. Apple has not confirmed the leaks, maintaining their typical pre-launch secrecy. Industry insiders expect an official announcement at WWDC 2026.""",
        "url": "https://www.theverge.com/2025/11/16/apple-vision-pro-2-leaked",
        "published_at": datetime.now() - timedelta(days=1)
    },
    {
        "title": "Tesla's New Battery Technology Promises 1000-Mile Range Electric Vehicles",
        "content": """Tesla has filed patents for a revolutionary battery chemistry that could enable electric vehicles with over 1,000 miles of range on a single charge. The solid-state lithium-metal batteries achieve energy densities of 500 Wh/kg—nearly double current lithium-ion technology.

The breakthrough involves a proprietary electrolyte formulation that prevents dendrite formation, the primary failure mode in lithium-metal batteries. Tesla's engineers developed a self-healing polymer membrane that repairs micro-fractures during charge cycles, dramatically extending battery lifespan.

CEO Elon Musk tweeted: "Range anxiety will become a thing of the past. We're targeting 1M+ mile battery warranties." The batteries also support 350kW ultra-fast charging, enabling 80% charge in under 10 minutes—comparable to gasoline refueling times.

Production challenges remain, with manufacturing costs currently 3x higher than conventional batteries. However, Tesla projects achieving cost parity by 2028 through automated production at their Nevada Gigafactory. The technology will debut in the next-generation Roadster, expected in late 2026.

Environmental implications are significant. The batteries eliminate cobalt entirely and reduce lithium requirements by 70%. Recycling rates approach 98%, creating a nearly closed-loop manufacturing system. Transportation sector emissions could drop by an estimated 2 gigatons annually if the technology scales globally.""",
        "url": "https://techcrunch.com/2025/11/13/tesla-1000-mile-battery-breakthrough",
        "published_at": datetime.now() - timedelta(days=4)
    },
    {
        "title": "SpaceX Starship Successfully Completes First Mars Trajectory Test",
        "content": """SpaceX's Starship spacecraft has successfully completed a Mars trajectory simulation, marking a crucial milestone toward the first crewed mission to the Red Planet. The uncrewed test vehicle executed a precise trans-Mars injection burn and demonstrated in-space refueling capabilities.

The mission launched from Starbase, Texas, deploying into low Earth orbit before receiving fuel from three tanker Starships—validating the orbital refueling architecture critical for Mars missions. After refueling, the spacecraft performed a 6-minute engine burn, achieving the velocity and trajectory required for Mars transfer.

While the test didn't actually travel to Mars, the spacecraft reached the equivalent energy state and executed all planned maneuvers in Earth orbit. Engineers gathered critical data on thermal protection, life support systems, and long-duration space operations.

Elon Musk confirmed plans for the first crewed Mars mission in the 2028 launch window, stating "We're not just testing rockets—we're building the foundations of a multiplanetary civilization." NASA has contracted SpaceX for cargo delivery missions beginning in 2027.

The success accelerates timelines for lunar missions as well, with Artemis III astronauts now expected to use a modified Starship for the 2026 Moon landing. Technical challenges remain, particularly in developing reliable life support for the 6-month Mars journey and creating sustainable habitats on the Martian surface.""",
        "url": "https://www.theverge.com/2025/11/12/spacex-mars-trajectory-test",
        "published_at": datetime.now() - timedelta(days=5)
    },
    {
        "title": "Microsoft Unveils Holographic AI Assistant with Physical Presence",
        "content": """Microsoft Research has demonstrated HoloAssist, a holographic AI assistant that combines large language models with mixed reality projection to create what the company calls "physically present AI." The system uses advanced holographic displays and spatial computing to project lifelike AI avatars into physical spaces.

Unlike traditional screen-based assistants, HoloAssist appears as a three-dimensional figure that can move around rooms, gesture naturally, and maintain eye contact. The system leverages Microsoft's Azure AI services and real-time rendering technology to create responsive, contextually aware interactions.

Dr. Alex Kipman, Technical Fellow at Microsoft, demonstrated the technology at the company's annual developer conference: "This represents the convergence of AI intelligence and spatial computing. Your AI assistant isn't confined to a device—it exists in your space, understanding your environment and collaborating naturally."

Applications extend beyond consumer use. Medical professionals are testing HoloAssist for surgical planning, where the AI can visualize patient anatomy in 3D and suggest procedural approaches. Educators are using the technology for interactive lessons, while industrial designers collaborate with AI avatars on 3D product prototypes.

The system requires specialized hardware currently priced at $5,000, limiting initial deployment to enterprise customers. Microsoft plans consumer versions within 2-3 years as component costs decrease. Privacy advocates have raised concerns about always-on environmental scanning, prompting Microsoft to implement strict data controls and local processing options.""",
        "url": "https://techcrunch.com/2025/11/11/microsoft-holographic-ai-assistant",
        "published_at": datetime.now() - timedelta(days=6)
    },
    {
        "title": "Global Internet Outage: Undersea Cable Damage Disrupts Asia-Pacific Region",
        "content": """A major undersea fiber optic cable failure has caused widespread internet disruptions across the Asia-Pacific region, affecting over 500 million users. The damage to the Asia-America Gateway (AAG) cable system occurred approximately 150 kilometers off the coast of Vietnam.

Preliminary reports suggest a maritime vessel's anchor severed the cable during severe weather conditions. The AAG system carries significant data traffic between Southeast Asia and the United States, with the outage reducing regional bandwidth capacity by approximately 40%.

Internet service providers across Vietnam, Thailand, Singapore, and Hong Kong report severe degradation of international connectivity. Domestic services remain operational, but access to global content platforms, cloud services, and international communications has been severely impacted.

Repair operations are underway, with specialized cable-laying vessels dispatched to the damage site. Engineers estimate 2-3 weeks for complete restoration, though partial service may resume within days as traffic reroutes through alternate cable systems.

The incident highlights the fragility of global internet infrastructure, concentrated in approximately 400 undersea cables carrying 99% of international data traffic. Experts advocate for redundancy improvements and more resilient cable protection systems to prevent similar incidents. Some nations are investigating satellite-based backup systems to maintain connectivity during cable failures.""",
        "url": "https://www.reuters.com/technology/2025/11/10/asia-internet-cable-outage",
        "published_at": datetime.now() - timedelta(days=7)
    },
    {
        "title": "Meta Announces Shutdown of Facebook Gaming, Pivots to AI Content Creation",
        "content": """Meta has announced the discontinuation of Facebook Gaming, its gaming-focused platform and streaming service, effective January 31, 2026. The decision reflects Meta's strategic pivot toward AI-driven content creation tools and metaverse development.

The closure affects thousands of gaming creators who built audiences on the platform. Meta will offer migration tools to help streamers transition to alternative platforms, along with a $50 million creator fund to support the transition. Partners with active contracts will receive compensation for early termination.

Mark Zuckerberg explained the decision in a company memo: "Gaming remains important to Meta, but we're refocusing resources on AI tools that empower creators across all content types. Our new AI Studio platform will enable creators to generate interactive content at unprecedented scale."

The announcement follows disappointing performance metrics, with Facebook Gaming capturing only 8% of the game streaming market compared to Twitch's 72% and YouTube Gaming's 20%. Despite significant investment, the platform failed to attract marquee streamers or develop a distinctive competitive advantage.

Industry analysts view this as part of Meta's broader restructuring toward artificial intelligence and virtual reality. The company recently announced a $30 billion investment in AI infrastructure and development, positioning itself as a leader in generative AI technologies. Former Facebook Gaming employees will be reassigned to Reality Labs and AI research divisions.""",
        "url": "https://www.theverge.com/2025/11/09/meta-facebook-gaming-shutdown",
        "published_at": datetime.now() - timedelta(days=8)
    },
    {
        "title": "Breakthrough in Fusion Energy: Startup Achieves Net Positive Output in Compact Reactor",
        "content": """Commonwealth Fusion Systems (CFS) has achieved a major milestone in fusion energy, producing more energy from fusion reactions than required to sustain them—in a reactor one-tenth the size of previous designs. The achievement brings commercial fusion power significantly closer to reality.

The SPARC reactor produced 120 megajoules of fusion energy from 50 megajoules of input energy, achieving a Q-factor of 2.4. This surpasses the landmark Q>1 threshold required for practical power generation. The compact design uses high-temperature superconducting magnets to create the intense magnetic fields necessary for fusion in a much smaller footprint.

Dr. Dennis Whyte, CFS CEO and former MIT professor, stated: "This validates our entire approach. We can build economically viable fusion plants that fit on a few acres rather than requiring massive facilities. Commercial fusion power is now an engineering challenge, not a physics problem."

The technology could revolutionize energy production, offering clean, virtually limitless power without carbon emissions or long-lived radioactive waste. A single fusion plant could power a city the size of Boston using fuel derived from ordinary water.

CFS plans to break ground on the first commercial demonstration plant, ARC, in 2027, with operations beginning in 2030. Initial capacity will be 500 megawatts—enough for approximately 150,000 homes. The company has raised $2 billion from investors including Bill Gates and Google, with several governments expressing interest in deployment agreements.""",
        "url": "https://www.technologyreview.com/2025/11/08/fusion-breakthrough-cfs",
        "published_at": datetime.now() - timedelta(days=9)
    },
    {
        "title": "Apple Faces $2B EU Fine for App Store Monopoly Practices",
        "content": """The European Commission has imposed a €1.8 billion ($2 billion) fine on Apple for anti-competitive practices related to the App Store. The ruling concludes a four-year investigation into Apple's restrictions on alternative payment systems and app distribution methods.

The Commission found Apple violated EU competition law by preventing app developers from informing users about alternative, cheaper payment options outside the App Store. Apple's 30% commission on in-app purchases was determined to constitute an abuse of dominant market position.

European Competition Commissioner Margrethe Vestager stated: "Apple's practices have inflated costs for consumers and stifled innovation. This decision ensures that European users benefit from true competition in the digital marketplace."

In addition to the fine, Apple must allow third-party app stores on iOS devices within the EU and permit developers to use alternative payment processing systems without penalty. The changes must be implemented within six months, with ongoing compliance monitoring.

Apple announced plans to appeal, arguing their app review processes protect user security and privacy—value that justifies their business model. However, legal experts predict limited success given the strength of the EU's evidence and precedent from previous tech antitrust cases.

The ruling may influence similar investigations in the United States, Japan, and South Korea. It represents the EU's continued aggressive stance on regulating major technology platforms and could reshape app ecosystem economics globally.""",
        "url": "https://www.reuters.com/technology/2025/11/07/apple-eu-fine-app-store",
        "published_at": datetime.now() - timedelta(days=10)
    },
    {
        "title": "Researchers Develop AI That Can Predict Alzheimer's Decade Before Symptoms",
        "content": """A team of neuroscientists at Stanford University has developed an AI system that can predict Alzheimer's disease development up to 10 years before clinical symptoms emerge. The breakthrough could enable preventative interventions that dramatically slow or prevent disease progression.

The AI model analyzes subtle patterns in brain imaging, genetic markers, and cerebrospinal fluid proteins that precede traditional diagnostic indicators. In validation studies involving 5,000 patients, the system achieved 94% accuracy in predicting which individuals would develop Alzheimer's within a decade.

Dr. Michelle Chen, lead researcher, explained: "Current diagnosis occurs after significant irreversible brain damage. Our AI identifies the disease during the preclinical phase when interventions are most effective. This could change Alzheimer's from a progressive degenerative condition to a manageable chronic disease."

The system identified novel biomarker combinations previously unknown to researchers, suggesting AI can discover disease mechanisms that elude traditional scientific methods. Several biomarkers relate to immune system function, supporting emerging theories about inflammation's role in neurodegeneration.

Pharmaceutical companies are now developing targeted therapies for early-stage Alzheimer's, with clinical trials beginning in 2026. The AI system will be deployed at major medical centers to identify high-risk patients who could benefit from experimental treatments.

Ethical considerations include potential psychological impact of early diagnosis and insurance discrimination concerns. Patient advocacy groups emphasize the need for comprehensive support systems and legal protections alongside medical innovations.""",
        "url": "https://www.technologyreview.com/2025/11/06/ai-alzheimers-prediction",
        "published_at": datetime.now() - timedelta(days=11)
    },
    {
        "title": "GitHub Copilot Surpasses Human Developers in Productivity Study",
        "content": """A comprehensive study by MIT and GitHub reveals that developers using GitHub Copilot complete coding tasks 55% faster than those without AI assistance, while maintaining equivalent code quality and bug rates. The findings challenge assumptions about AI's role in software development.

The six-month study tracked 2,000 professional developers across various experience levels and programming languages. Junior developers showed the most dramatic improvements, with productivity gains reaching 75% for routine coding tasks. Senior developers benefited primarily from AI handling boilerplate code, freeing time for architectural decisions.

Dr. Robert Miller, MIT professor and study lead, noted: "We're witnessing a fundamental shift in software development. Copilot isn't replacing developers—it's eliminating tedious aspects of coding, allowing humans to focus on creative problem-solving and system design."

Code quality metrics remained consistent between AI-assisted and traditional development, with similar bug rates and maintainability scores. However, developers reported higher job satisfaction and reduced burnout when using AI tools, citing decreased frustration with repetitive tasks.

The economic implications are significant. Companies using AI coding assistants report 30-40% reductions in development timelines and proportional cost savings. Some enterprises are restructuring development teams, reducing junior positions while expanding architect and design roles.

Concerns about over-reliance on AI tools persist, with educators emphasizing the importance of foundational programming knowledge. There's debate about whether extensive AI assistance during training adequately prepares developers to work without assistance or understand underlying system behaviors.""",
        "url": "https://techcrunch.com/2025/11/05/github-copilot-productivity-study",
        "published_at": datetime.now() - timedelta(days=12)
    }
]

# Sample users for annotations and notes
DUMMY_USERS = [
    {"id": "user-john", "name": "John Smith"},
    {"id": "user-sarah", "name": "Sarah Johnson"},
    {"id": "user-mike", "name": "Mike Chen"},
    {"id": "user-emily", "name": "Emily Davis"}
]

# Sample annotations
DUMMY_ANNOTATIONS = [
    "This aligns perfectly with our Q4 roadmap. We should prioritize this in the next sprint.",
    "Contradicts the findings from the Stanford study published last month. Need to verify sources.",
    "Potential partnership opportunity here. Flagging for BD team review.",
    "This could impact our product strategy significantly. Scheduling a team discussion.",
    "Important regulatory implications for our EU operations. Legal team should review.",
    "Great insight for the investor pitch deck. Adding to slides.",
    "This technology could disrupt our entire market. Competitive analysis needed urgently.",
    "Validation of our approach. This gives us confidence to move forward.",
    "Concerning trend that affects multiple product lines. Cross-team coordination required."
]

# Sample notes
DUMMY_NOTES = [
    "Follow up with engineering team about feasibility of implementing similar approach.",
    "Schedule call with CTO to discuss implications for our tech stack.",
    "Add to reading list for team onboarding materials.",
    "Research similar implementations in our industry vertical.",
    "Consider for next quarterly strategy review presentation.",
    "Bookmark for reference in upcoming whitepaper.",
    "Share with product team for feature ideation session.",
    "Potential blog post topic for our tech blog.",
    "Add to competitive intelligence report."
]

# Sample workspaces
DUMMY_WORKSPACES = [
    {
        "name": "AI Research Team",
        "owner_id": "user-john",
        "member_ids": ["user-sarah", "user-mike"]
    },
    {
        "name": "Q4 Strategy Review",
        "owner_id": "user-sarah",
        "member_ids": ["user-john", "user-emily"]
    },
    {
        "name": "Competitive Intelligence",
        "owner_id": "user-mike",
        "member_ids": ["user-john", "user-sarah", "user-emily"]
    }
]

def load_dummy_data():
    """
    Load all dummy data into the ZeitConnect system
    This should be called after the app starts
    """
    import requests
    import time
    
    BASE_URL = "http://localhost:8000/api"
    
    print("🚀 Loading dummy data into ZeitConnect...")
    
    # Load sources
    print("\n📡 Creating news sources...")
    source_ids = []
    for source in DUMMY_SOURCES:
        try:
            response = requests.post(f"{BASE_URL}/sources", json=source)
            if response.status_code == 200:
                source_id = response.json()["id"]
                source_ids.append(source_id)
                print(f"  ✓ Created: {source['name']}")
            time.sleep(0.1)
        except Exception as e:
            print(f"  ✗ Error creating source: {e}")
    
    # Load articles
    print("\n📰 Ingesting articles...")
    article_ids = []
    for i, article in enumerate(DUMMY_ARTICLES):
        try:
            article_data = {
                **article,
                "source_id": source_ids[i % len(source_ids)],
                "url": str(article["url"]),
                "published_at": article["published_at"].isoformat()
            }
            response = requests.post(f"{BASE_URL}/ingest", json=article_data)
            if response.status_code == 200:
                article_id = response.json()["id"]
                article_ids.append(article_id)
                print(f"  ✓ Ingested: {article['title'][:60]}...")
            time.sleep(0.1)
        except Exception as e:
            print(f"  ✗ Error ingesting article: {e}")
    
    # Generate summaries
    print("\n🤖 Generating AI summaries...")
    for article_id in article_ids[:8]:  # Summarize first 8 articles
        try:
            response = requests.post(f"{BASE_URL}/summarize/{article_id}")
            if response.status_code == 200:
                print(f"  ✓ Summarized article {article_id[:8]}")
            time.sleep(0.1)
        except Exception as e:
            print(f"  ✗ Error generating summary: {e}")
    
    # Create workspaces
    print("\n👥 Creating workspaces...")
    workspace_ids = []
    for workspace in DUMMY_WORKSPACES:
        try:
            response = requests.post(f"{BASE_URL}/workspaces", json=workspace)
            if response.status_code == 200:
                workspace_id = response.json()["id"]
                workspace_ids.append(workspace_id)
                print(f"  ✓ Created: {workspace['name']}")
            time.sleep(0.1)
        except Exception as e:
            print(f"  ✗ Error creating workspace: {e}")
    
    # Add annotations
    print("\n💬 Adding annotations...")
    for article_id in article_ids[:6]:
        for _ in range(random.randint(1, 3)):
            try:
                annotation = {
                    "article_id": article_id,
                    "user_id": random.choice(DUMMY_USERS)["id"],
                    "content": random.choice(DUMMY_ANNOTATIONS)
                }
                response = requests.post(f"{BASE_URL}/annotations", json=annotation)
                if response.status_code == 200:
                    print(f"  ✓ Added annotation to article {article_id[:8]}")
                time.sleep(0.1)
            except Exception as e:
                print(f"  ✗ Error adding annotation: {e}")
    
    # Add notes
    print("\n📝 Adding notes...")
    for article_id in article_ids[:6]:
        for _ in range(random.randint(1, 2)):
            try:
                note = {
                    "article_id": article_id,
                    "user_id": random.choice(DUMMY_USERS)["id"],
                    "content": random.choice(DUMMY_NOTES)
                }
                response = requests.post(f"{BASE_URL}/notes", json=note)
                if response.status_code == 200:
                    print(f"  ✓ Added note to article {article_id[:8]}")
                time.sleep(0.1)
            except Exception as e:
                print(f"  ✗ Error adding note: {e}")
    
    print("\n✅ Dummy data loading complete!")
    print(f"\n📊 Summary:")
    print(f"  • News Sources: {len(source_ids)}")
    print(f"  • Articles: {len(article_ids)}")
    print(f"  • Workspaces: {len(workspace_ids)}")
    print(f"  • Summaries: ~{len(article_ids[:8])}")
    print(f"  • Annotations: ~{len(article_ids[:6]) * 2}")
    print(f"  • Notes: ~{len(article_ids[:6]) * 1.5}")
    print(f"\n🌐 Visit http://localhost:8000/docs to explore the API")

if __name__ == "__main__":
    print("⏳ Waiting 3 seconds for server to start...")
    import time
    time.sleep(3)
    load_dummy_data()