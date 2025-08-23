import os
import random
from collections import Counter
from reportlab.lib.pagesizes import A4, portrait
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, PageBreak, Paragraph, Image, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm

# Sett dette til mappen hvor du har pakket ut items_1.21.6.zip
ICON_DIR = "graphics"

# Ikoner for progressbar
DIRT_ICON = os.path.join(ICON_DIR, "dirt2d.jpg")
DIRT_TRANSPARENT_ICON = os.path.join(ICON_DIR, "dirt2d_transparent_whitebg.png")
COMMAND_ICON = os.path.join(ICON_DIR, "commandblock2d.jpg")

# Hele mappingen (overskrift + ikon)
levels = {
    1: ("Slå ditt første tre!", "minecraft_oak_log.png"),
    2: ("Bygg et hus av treplanker!", "minecraft_oak_planks.png"),
    3: ("Grav deg dypere!", "minecraft_stone_pickaxe.png"),
    4: ("Bygg sterkere murer!", "minecraft_bricks.png"),
    5: ("Finn diamantene!", "minecraft_diamond.png"),
    6: ("Pass deg for creeperen!", "minecraft_creeper_spawn_egg.png"),
    7: ("Utforsk Nether!", "minecraft_netherrack.png"),
    8: ("Brygg en trylledrikk!", "minecraft_potion.png"),
    9: ("Slå Ender Dragon!", "minecraft_dragon_head.png"),
    10: ("Du er en ekte MathCrafter!", "minecraft_gold_block.png"),
    11: ("Tem en ulv som følgesvenn!", "minecraft_wolf_spawn_egg.png"),
    12: ("Fang en zombie i en felle!", "minecraft_zombie_spawn_egg.png"),
    13: ("Besøk en landsby og bytt med bøndene!", "minecraft_villager_spawn_egg.png"),
    14: ("Plant en åker med hvete!", "minecraft_wheat.png"),
    15: ("Smelt jern i ovnen!", "minecraft_iron_ingot.png"),
    16: ("Bygg en seng og sov gjennom natten!", "minecraft_white_bed.png"),
    17: ("Lag et skjold for beskyttelse!", "minecraft_shield.png"),
    18: ("Få tak i redstone og lag en mekanisme!", "minecraft_redstone.png"),
    19: ("Lag et kart over verden din!", "minecraft_map.png"),
    20: ("Bygg en Nether-portal!", "minecraft_obsidian.png"),
    21: ("Oppdag en Nether-festning!", "minecraft_blaze_rod.png"),
    22: ("Lag en brewing stand!", "minecraft_brewing_stand.png"),
    23: ("Fang en heks!", "minecraft_witch_spawn_egg.png"),
    24: ("Bygg et tårn av stein!", "minecraft_stone_bricks.png"),
    25: ("Tem en hest!", "minecraft_horse_spawn_egg.png"),
    26: ("Lag en bue!", "minecraft_bow.png"),
    27: ("Slåss mot en Enderman!", "minecraft_ender_pearl.png"),
    28: ("Utforsk en forlatt gruve!", "minecraft_minecart.png"),
    29: ("Finn gull!", "minecraft_gold_ingot.png"),
    30: ("Bygg en bro av stein!", "minecraft_cobblestone.png"),
    31: ("Fang en fisk!", "minecraft_fishing_rod.png"),
    32: ("Bygg et lager!", "minecraft_chest.png"),
    33: ("Bygg en enchanting table!", "minecraft_enchanting_table.png"),
    34: ("Enchant ditt første sverd!", "minecraft_enchanted_book.png"),
    35: ("Bygg en jern-golem!", "minecraft_iron_golem_spawn_egg.png"),
    36: ("Bygg et fyrtårn!", "minecraft_sea_lantern.png"),
    37: ("Utforsk et ørkentempel!", "minecraft_sandstone.png"),
    38: ("Finn en igloo!", "minecraft_snowball.png"),
    39: ("Samle is!", "minecraft_ice.png"),
    40: ("Bygg et hus av glass!", "minecraft_glass.png"),
    41: ("Brygg en healing potion!", "minecraft_potion.png"),
    42: ("Fang en slime!", "minecraft_slime_ball.png"),
    43: ("Lag et fyrverkeri!", "minecraft_firework_rocket.png"),
    44: ("Utforsk et jungeltempel!", "minecraft_tripwire_hook.png"),
    45: ("Fang en papegøye!", "minecraft_parrot_spawn_egg.png"),
    46: ("Bygg en bambus-bro!", "minecraft_bamboo.png"),
    47: ("Finn en skogsmansion!", "minecraft_totem_of_undying.png"),
    48: ("Slåss mot en vex!", "minecraft_vex_spawn_egg.png"),
    49: ("Bygg en hemmelig base!", "minecraft_ladder.png"),
    50: ("Bygg en jernbane!", "minecraft_rail.png"),
    51: ("Tem en katt!", "minecraft_cat_spawn_egg.png"),
    52: ("Fang en rev!", "minecraft_sweet_berries.png"),
    53: ("Finn et skattekart!", "minecraft_compass.png"),
    54: ("Grav opp en skatt!", "minecraft_filled_map.png"),
    55: ("Bygg en havn!", "minecraft_oak_boat.png"),
    56: ("Utforsk et ocean monument!", "minecraft_prismarine.png"),
    57: ("Slåss mot guardians!", "minecraft_guardian_spawn_egg.png"),
    58: ("Skaff en sponge!", "minecraft_sponge.png"),
    59: ("Tem en skilpadde!", "minecraft_turtle_spawn_egg.png"),
    60: ("Bygg en øy-base!", "minecraft_kelp.png"),
    61: ("Bygg en redstone-heis!", "minecraft_piston.png"),
    62: ("Lag en automatisk dør!", "minecraft_oak_door.png"),
    63: ("Lag en felle!", "minecraft_dispenser.png"),
    64: ("Lag en redstone-klokke!", "minecraft_clock.png"),
    65: ("Bygg en beacon!", "minecraft_beacon.png"),
    66: ("Skaff et netherite-sverd!", "minecraft_netherite_sword.png"),
    67: ("Finn ancient debris!", "minecraft_ancient_debris.png"),
    68: ("Brygg en brannresistens-potion!", "minecraft_magma_cream.png"),
    69: ("Utforsk en bastion remnant!", "minecraft_piglin_spawn_egg.png"),
    70: ("Bygg en base i Nether!", "minecraft_nether_bricks.png"),
    71: ("Slåss mot piglins!", "minecraft_zombified_piglin_spawn_egg.png"),
    72: ("Tem en strider!", "minecraft_strider_spawn_egg.png"),
    73: ("Bygg en portal til The End!", "minecraft_end_portal_frame.png"),
    74: ("Slåss mot shulkers!", "minecraft_shulker_shell.png"),
    75: ("Finn en Elytra!", "minecraft_elytra.png"),
    76: ("Fly med Elytra!", "minecraft_firework_rocket.png"),
    77: ("Samle chorus fruit!", "minecraft_chorus_fruit.png"),
    78: ("Lag en enderman-farm!", "minecraft_ender_eye.png"),
    79: ("Slåss mot Wither!", "minecraft_wither_skeleton_skull.png"),
    80: ("Skaff en nether star!", "minecraft_nether_star.png"),
    81: ("Bygg et fyrtårn med beacon!", "minecraft_beacon.png"),
    82: ("Lag et kart over Nether!", "minecraft_compass.png"),
    83: ("Bygg en base i The End!", "minecraft_end_stone.png"),
    84: ("Fang en villager!", "minecraft_villager_spawn_egg.png"),
    85: ("Bygg en jernfarm!", "minecraft_iron_block.png"),
    86: ("Lag en melonfarm!", "minecraft_melon.png"),
    87: ("Lag en sukkerørfarm!", "minecraft_sugar_cane.png"),
    88: ("Lag en automatisk farm!", "minecraft_observer.png"),
    89: ("Bygg en XP-farm!", "minecraft_experience_bottle.png"),
    90: ("Skaff full diamond armor!", "minecraft_diamond_chestplate.png"),
    91: ("Fang en phantom!", "minecraft_phantom_spawn_egg.png"),
    92: ("Brygg en potion of night vision!", "minecraft_potion.png"),
    93: ("Utforsk en mangrovesump!", "minecraft_mangrove_log.png"),
    94: ("Bygg med mud!", "minecraft_mud.png"),
    95: ("Finn en geit i fjellet!", "minecraft_goat_spawn_egg.png"),
    96: ("Skaff kobber!", "minecraft_copper_ingot.png"),
    97: ("Lag en lightning rod!", "minecraft_lightning_rod.png"),
    98: ("Bruk et spyglass!", "minecraft_spyglass.png"),
    99: ("Utforsk en ancient city!", "minecraft_sculk.png"),
    100: ("Du har mestret MathCraft!", "minecraft_dragon_egg.png"),
}

def lag_progressbar(sidenr, total_sider, table_width, left_margin=0, block_size=8*mm):
    """Lag progressbar med dirt-blokker og command block på slutten"""
    # Bruk 25 blokker i stedet for 100 for bedre synlighet
    progress_blocks = 25
    filled = int((sidenr / total_sider) * progress_blocks)
    empty = progress_blocks - filled
    
    # Beregn hvor mange blokker som får plass i tabellbredden
    total_blocks = progress_blocks + 1  # +1 for command block
    block_width = table_width / total_blocks
    
    # Sørg for at blokkene er kvadratiske ved å bruke den minste av bredde og høyde
    square_size = min(block_width, block_size)
    
    # Legg til en tom celle til venstre for å matche tabellens venstre margin
    row = [""]  # Tom celle for venstre margin
    
    # Beregn delvis fremgang for siste blokken
    partial_progress = (sidenr / total_sider) * progress_blocks - filled
    
    # Fylte blokker (helt opake)
    for _ in range(filled):
        row.append(Image(DIRT_ICON, width=square_size, height=square_size))
    
    # Delvis fylt blokk (halvveis transparent) hvis det er delvis fremgang
    if partial_progress > 0:
        # Bruk dirt2d_transparent_whitebg.png som indikator på delvis fremgang
        transparent_dirt = Image(DIRT_TRANSPARENT_ICON, width=square_size, height=square_size)
        row.append(transparent_dirt)
        empty -= 1  # Reduser antall tomme blokker
    
    # Tomme blokker (lys grå plassholdere)
    for _ in range(empty):
        cell = Table([[" "]], colWidths=square_size, rowHeights=square_size)
        cell.setStyle(TableStyle([
            ("BOX", (0,0), (-1,-1), 0.25, colors.lightgrey),
        ]))
        row.append(cell)
    # Command block til slutt
    row.append(Image(COMMAND_ICON, width=square_size, height=square_size))

    # Opprett tabell med venstre margin - første kolonne er tom for margin
    progress_table = Table([row], colWidths=[left_margin] + [square_size] * total_blocks)
    
    return progress_table

def lag_reward_side(ark_nr, total_ark, oppgave_teller, seed=None):
    """Lag en spesiell reward-side med symbol i midten og oppgaver rundt"""
    if seed is not None:
        random.seed(seed)

    sidebredde, sidehøyde = portrait(A4)
    col_widths = [(sidebredde - 40) * 0.08, (sidebredde - 40) * 0.25] * 3
    row_height = (sidehøyde - 140) / 15
    font_size = 12

    styles = getSampleStyleSheet()
    header_style = ParagraphStyle(
        "Header",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=16,
        textColor=colors.gold,
        alignment=0,
        spaceAfter=10,
    )
    
    reward_style = ParagraphStyle(
        "Reward",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=20,
        textColor=colors.orange,
        alignment=1,
        spaceAfter=15,
    )

    elements = []

    # Spesiell overskrift for reward-side
    overskrift_tekst, ikon_fil = levels[ark_nr]
    overskrift = f"🎉 REWARD! 🎉 - Level {ark_nr}: {overskrift_tekst}"
    tekst = Paragraph(overskrift, header_style)
    
    elements.append(tekst)
    elements.append(Spacer(1, 10))

    # Stort reward-symbol i midten
    ikon_path = os.path.join(ICON_DIR, ikon_fil)
    stort_ikon = Image(ikon_path, width=60*mm, height=60*mm)
    
    # Sentrer ikonet
    ikon_table = Table([[stort_ikon]], colWidths=[sidebredde-40])
    ikon_table.setStyle(TableStyle([
        ("ALIGN", (0,0), (-1,-1), "CENTER"),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ]))
    
    elements.append(ikon_table)
    elements.append(Spacer(1, 15))

    # Reward-melding
    reward_melding = f"Gratulerer! Du har oppnådd Level {ark_nr}!"
    reward_tekst = Paragraph(reward_melding, reward_style)
    elements.append(reward_tekst)
    elements.append(Spacer(1, 10))

    # Generer 27 oppgaver for reward-side (redusert fra 42 for å gi plass til symbolene)
    oppgaver = []
    for i in range(27):
        if random.random() < 0.15:
            a = random.choice([1, 10])
        else:
            a = random.randint(2, 9)
        b = random.randint(1, 10)
        oppgaver.append((f"{i+1}", f"{a} × {b} ="))
        oppgave_teller[(a, b)] += 1

    # Del opp i 3 kolonner - 9 oppgaver per kolonne
    col1, col2, col3 = oppgaver[:9], oppgaver[9:18], oppgaver[18:27]
    data = []
    
    # 9 rader med alle tre kolonner
    for r in range(9):
        data.append([col1[r][0], col1[r][1], col2[r][0], col2[r][1], col3[r][0], col3[r][1]])

    table = Table(data, colWidths=col_widths, rowHeights=row_height)
    table.setStyle(TableStyle([
        ("FONTNAME", (0,0), (-1,-1), "Helvetica"),
        ("FONTSIZE", (0,0), (-1,-1), font_size),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("BOX", (0,0), (-1,-1), 0.5, colors.lightgrey),
        ("INNERGRID", (0,0), (-1,-1), 0.25, colors.lightgrey),
    ]))

    for c in [0,2,4]:
        table.setStyle(TableStyle([
            ("BACKGROUND", (c,0), (c,-1), colors.whitesmoke),
            ("FONTNAME", (c,0), (c,-1), "Courier-Bold"),
            ("ALIGN", (c,0), (c,-1), "CENTER"),
            ("TEXTCOLOR", (c,0), (c,-1), colors.darkgray),
        ]))

    elements.append(table)

    # Progressbar
    elements.append(Spacer(1, 5*mm))
    table_width = sum(col_widths)
    elements.append(lag_progressbar(ark_nr, total_ark, table_width, left_margin=-4*mm))

    # Poengsum
    elements.append(Spacer(1, 5*mm))
    poeng_table = Table([["Poengsum: ______ / 27"]], colWidths=[sidebredde-40], rowHeights=8*mm)
    poeng_table.setStyle(TableStyle([
        ("FONTNAME", (0,0), (-1,-1), "Helvetica-Bold"),
        ("FONTSIZE", (0,0), (-1,-1), font_size),
        ("ALIGN", (0,0), (-1,-1), "CENTER"),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ]))
    elements.append(poeng_table)

    return elements

def lag_side(ark_nr, total_ark, oppgave_teller, seed=None):
    if seed is not None:
        random.seed(seed)

    sidebredde, sidehøyde = portrait(A4)
    col_widths = [(sidebredde - 40) * 0.08, (sidebredde - 40) * 0.25] * 3
    row_height = (sidehøyde - 140) / 15  # Redusert fra 120 til 140 for å gi plass til progressbar
    font_size = 12

    styles = getSampleStyleSheet()
    header_style = ParagraphStyle(
        "Header",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=16,
        textColor=colors.green,
        alignment=0,
        spaceAfter=10,
    )

    elements = []

    # Overskrift + ikon fra levels dictionary
    overskrift_tekst, ikon_fil = levels[ark_nr]
    overskrift = f"MathCraft – Level {ark_nr}: {overskrift_tekst}"
    tekst = Paragraph(overskrift, header_style)
    ikon_path = os.path.join(ICON_DIR, ikon_fil)
    ikon = Image(ikon_path, width=12*mm, height=12*mm)

    header_table = Table([[tekst, ikon]], colWidths=[sidebredde-80, 40])
    header_table.setStyle(TableStyle([
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("ALIGN", (1,0), (1,0), "RIGHT"),
    ]))
    elements.append(header_table)
    elements.append(Spacer(1, 6))

    # Generer 42 oppgaver
    oppgaver = []
    for i in range(42):
        if random.random() < 0.15:
            a = random.choice([1, 10])
        else:
            a = random.randint(2, 9)
        b = random.randint(1, 10)
        oppgaver.append((f"{i+1}", f"{a} × {b} ="))
        oppgave_teller[(a, b)] += 1

    # Del opp i 3 kolonner á 14 rader
    col1, col2, col3 = oppgaver[:14], oppgaver[14:28], oppgaver[28:]
    data = []
    for r in range(14):
        data.append([col1[r][0], col1[r][0], col2[r][0], col2[r][1], col3[r][0], col3[r][1]])

    table = Table(data, colWidths=col_widths, rowHeights=row_height)
    table.setStyle(TableStyle([
        ("FONTNAME", (0,0), (-1,-1), "Helvetica"),
        ("FONTSIZE", (0,0), (-1,-1), font_size),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("BOX", (0,0), (-1,-1), 0.5, colors.lightgrey),
        ("INNERGRID", (0,0), (-1,-1), 0.25, colors.lightgrey),
    ]))

    for c in [0,2,4]:
        table.setStyle(TableStyle([
            ("BACKGROUND", (c,0), (c,-1), colors.whitesmoke),
            ("FONTNAME", (c,0), (c,-1), "Courier-Bold"),
            ("ALIGN", (c,0), (c,-1), "CENTER"),
            ("TEXTCOLOR", (c,0), (c,-1), colors.darkgray),
        ]))

    elements.append(table)

    # Progressbar
    elements.append(Spacer(1, 5*mm))  # 5mm margin over progressbar
    table_width = sum(col_widths)  # Total bredde av tabellen
    # Bruk samme venstre margin som tabellen (20mm fra venstre kant)
    elements.append(lag_progressbar(ark_nr, total_ark, table_width, left_margin=-4*mm))

    # Poengsum
    elements.append(Spacer(1, 5*mm))  # 5mm margin over poengsum
    poeng_table = Table([["Poengsum: ______ / 42"]], colWidths=[sidebredde-40], rowHeights=8*mm)
    poeng_table.setStyle(TableStyle([
        ("FONTNAME", (0,0), (-1,-1), "Helvetica-Bold"),
        ("FONTSIZE", (0,0), (-1,-1), font_size),
        ("ALIGN", (0,0), (-1,-1), "CENTER"),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
    ]))
    elements.append(poeng_table)

    return elements

def main():
    output_path = "mathcraft_100sider.pdf"
    doc = SimpleDocTemplate(output_path, pagesize=portrait(A4), leftMargin=20, rightMargin=20, topMargin=20, bottomMargin=30)

    elements = []
    oppgave_teller = Counter()
    total_ark = 100

    for i in range(1, total_ark+1):
        # Bruk reward-side for hver 10. side (10, 20, 30, osv.)
        if i % 10 == 0:
            elements.extend(lag_reward_side(i, total_ark, oppgave_teller, seed=i))
        else:
            elements.extend(lag_side(i, total_ark, oppgave_teller, seed=i))
        
        if i < total_ark:
            elements.append(PageBreak())

    # Oppsummering
    styles = getSampleStyleSheet()
    elements.append(PageBreak())
    elements.append(Paragraph("Oppsummering av gjennomførte oppgaver", styles["Heading1"]))

    summary_data = []
    for a in range(1, 11):
        for b in range(1, 11):
            summary_data.append([f"{a} × {b}", f"{oppgave_teller[(a, b)]} stk"])

    summary_table = Table(summary_data, colWidths=[200,200])
    summary_table.setStyle(TableStyle([
        ("FONTNAME", (0,0), (-1,-1), "Helvetica"),
        ("FONTSIZE", (0,0), (-1,-1), 12),
        ("ALIGN", (0,0), (-1,-1), "LEFT"),
        ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
        ("INNERGRID", (0,0), (-1,-1), 0.25, colors.lightgrey),
        ("BOX", (0,0), (-1,-1), 0.5, colors.lightgrey),
    ]))
    elements.append(summary_table)

    doc.build(elements)
    print(f"PDF generert: {output_path}")

if __name__ == "__main__":
    main()
