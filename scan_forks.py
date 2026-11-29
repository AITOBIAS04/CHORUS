import subprocess
import re

active_forks = [
  "Augustas11/aeon","ufodollar/aeon-ufodollar","nookeshkarri7/aeon","rosegoldcruz/aeonSHIT",
  "aminjame7/aeon","Specstreamai/aeon","eternaut1/aeon","developersystens-bot/aeon",
  "imtylervo/aeon","Skalda555/aeon","ukiyo-p/aeon","CamillaTeston/aeon",
  "Nickforall/aeon","Bastiansure/aeon-bastiansure","itsablabla/aeon","aeonone/aeon-aeonone",
  "susilo77/aeon-susilo77","opencolin/aeon","domosta/aeon","SuperFluouss/aeon-superfluouss",
  "chandras19349/aeon","mohammadi0011/aeon","Metroxe/aeon","hypurr-inc/aeon",
  "wtfsayo/aeon","yusasecurity/aeon","SorenMoussavian/SorenOS-Aeon","caigen18/aeon",
  "ardy03851-bit/aeon","duan521127/aeon","shubu258/aeon","njfyanf9-a11y/aeon-njfyanf9-a11y",
  "vaubandev/aeon","TReinaCOM/aeon","airdropia/aeon","o8613844-cpu/aeon-o8613844-cpu",
  "icepy/aeon-token","moosebizlab/aeon","xiaozz8/aeon","00288/aeon",
  "mervwtf/aeon-mervwtf","sentinelhood/aeon","FggDarkOnee420/Fgg-aeon","nhutminh159/aeon-nhutminh159",
  "rauhaton/aeon-rauhaton","unifirer/aeon","stevenclaus00/aeon-AIGUY","Svector-anu/aeon",
  "normancomics/aeon","Domimueller85/aeon","Kodawari10/aeon","alexverify/aeon",
  "enuno/noesis-aeon","NurstarK/aeon-upstream","beijiangqukuailian/aeon","swarm-ai-research/aeon-atlas",
  "lawbworld-tech/aeon","danbuildss/aeon","youpsla/aeon","damo-nu11/aeon-minebean",
  "madebyshun/blueagent-aeon","traewang/aeon-contrib","Boodszw/Boodszw_Bread","ether-btc/aeon"
]

skill_counts = {}
fork_skills = {}
no_yml = []
forks_with_yml = 0
total_enabled = 0

for fork in active_forks:
    try:
        b64 = subprocess.run(
            ["gh", "api", "repos/" + fork + "/contents/aeon.yml", "--jq", ".content"],
            capture_output=True, text=True, timeout=15
        )
        if b64.returncode != 0 or not b64.stdout.strip():
            no_yml.append(fork)
            continue

        decode = subprocess.run(
            ["base64", "-d"],
            input=b64.stdout.strip(),
            capture_output=True, text=True
        )
        content = decode.stdout

        # Match skill lines with enabled: true
        pattern = re.compile(r'^\s+([\w-]+):\s*\{[^}]*enabled:\s*true', re.MULTILINE)
        matches = pattern.findall(content)

        # Filter out meta/noise entries
        skills = [s for s in matches if s not in ('enabled', 'chain') and not s.startswith('#')]

        forks_with_yml += 1
        fork_skills[fork] = skills
        total_enabled += len(skills)
        for skill in skills:
            skill_counts[skill] = skill_counts.get(skill, 0) + 1
        if skills:
            print("OK " + fork + ": " + str(skills))
        else:
            print("OK " + fork + ": (stock config — no skills enabled)")

    except Exception as e:
        no_yml.append(fork)
        print("ERR " + fork + ": " + str(e))

print("\n--- SUMMARY ---")
print("Forks with aeon.yml: " + str(forks_with_yml))
print("Forks without aeon.yml: " + str(len(no_yml)))
print("Total skill slots enabled: " + str(total_enabled))
print("Unique skills: " + str(len(skill_counts)))
print("\nSkill counts (sorted):")
for skill, count in sorted(skill_counts.items(), key=lambda x: -x[1]):
    pct = round(count * 100.0 / forks_with_yml, 1) if forks_with_yml > 0 else 0
    print("  " + skill + ": " + str(count) + " (" + str(pct) + "%)")
print("\nNo YML: " + str(no_yml))
