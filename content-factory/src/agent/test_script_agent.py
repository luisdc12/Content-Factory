from agent.script_agent import build_script

story = """
Un usuario de Reddit contó que escuchó pasos en su casa a las 3 AM...
pero vivía solo.
"""

script = build_script(story)

print("\n===== SCRIPT GENERADO =====\n")
print(script)