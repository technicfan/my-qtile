# Copyright (c) 2024 Technicfan
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in
# all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.
#  _____ _____ ____ _   _ _   _ ___ ____ _____ _    _   _    ____ ____  _____    _  _____ ___ ___  _   _   _
# |_   _| ____/ ___| | | | \ | |_ _/ ___|  ___/ \  | \ | |  / ___|  _ \| ____|  / \|_   _|_ _/ _ \| \ | | | |
#   | | |  _|| |   | |_| |  \| || | |   | |_ / _ \ |  \| | | |   | |_) |  _|   / _ \ | |  | | | | |  \| | | |
#   | | | |__| |___|  _  | |\  || | |___|  _/ ___ \| |\  | | |___|  _ <| |___ / ___ \| |  | | |_| | |\  | |_|
#   |_| |_____\____|_| |_|_| \_|___\____|_|/_/   \_\_| \_|  \____|_| \_\_____/_/   \_\_| |___\___/|_| \_| (_)

import re

from libqtile.config import DropDown, Group, Match, ScratchPad

from modules.functions import myMusicPlayer

# temporary solution
myTerm = "kitty"

### GROUPS ###
groups = []

group_names = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]

group_layouts = [
    "monadtall",
    "monadtall",
    "monadtall",
    "monadtall",
    "monadtall",
    "monadtall",
    "monadtall",
    "monadtall",
    "monadtall",
    "max",
]

group_matches = [
    [Match(wm_class=re.compile(r"^(firefox|firefox-esr|librewolf)$"))],
    [],
    [],
    [],
    [Match(wm_class=re.compile(r"^(joplin|net.cozic.joplin_desktop)$"))],
    [
        Match(
            wm_class=re.compile(
                r"(^Minecraft\*? ([0-9]|\.)*$|com\.mojang\.minecraft|mcpelauncher-client|Vintage Story|steam_app_[0-9]+|minecraft.windows.exe)"
            ),
        ),
        Match(title=re.compile(r"^Minecraft\*? ([0-9]|\.)+")),
    ],
    [
        Match(
            wm_class=re.compile(
                r"^(bedrockOnLinux|noriskclient-launcher-v3|no-risk-client|PrismLauncher|org.prismlauncher.PrismLauncher|modrinth-app(-wrapped)?|com.modrinth.ModrinthApp|lunarclient|minecraft-launcher|mcpelauncher-ui-qt|io.mrarm.mcpelauncher-ui-qt|steam)$"
            )
        )
    ],
    [
        Match(
            wm_class=re.compile(
                r"^(vscodium|delphi32.exe|nvim|jetbrains-idea-ce|jetbrains-idea)$"
            )
        )
    ],
    [
        Match(
            wm_class=re.compile(
                r"^(discord|signal|WebApp-WhatsApp5304|WebApp-ChatGPT6070|GPT4All|lm studio|fluffychat|element|WebApp-Cinny7844|WebApp-OllamaWebUI0953)$"
            )
        ),
        Match(title="Alpaca"),
    ],
    [
        Match(
            wm_class=re.compile(
                r"^(VirtualBox\ Machine|virt\-manager|vmware|Waydroid)$"
            )
        ),
        Match(title=re.compile(r"^(VirtualBoxVM)$")),
    ],
]

group_labels = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"]
# group_labels = ["Ⅰ", "Ⅱ", "Ⅲ", "Ⅳ", "Ⅴ", "Ⅵ", "Ⅶ", "Ⅷ", "Ⅸ", "X"]
# group_labels = ["Ⅰ", "Ⅱ", "Ⅲ", "Ⅳ", "Ⅴ", "Ⅵ", "DEV", "CHAT", "VM", "MUS"]
# group_labels = ["Ⅰ", "Ⅱ", "Ⅲ", "Ⅳ", "Ⅴ", "Ⅵ", "Ⅶ", "DEV", "CHAT", "VM"]
# group_labels = ["WEB", "Ⅱ", "Ⅲ", "Ⅳ", "Ⅴ", "Ⅵ", "Ⅶ", "DEV", "CHAT", "VM"]

for i in range(len(group_names)):
    groups.append(
        Group(
            name=group_names[i],
            layout=group_layouts[i],
            label=group_labels[i].lower(),
            matches=group_matches[i],
        )
    )

### SCRATCHPADS ###
groups.append(
    ScratchPad(
        "scratchpad",
        [
            DropDown(
                "mixer",
                "pavucontrol",
                width=0.5,
                height=0.5,
                x=0.25,
                y=0.1,
                opacity=1,
                on_focus_lost_hide=False,
            ),
            DropDown(
                "term",
                myTerm,
                width=0.5,
                height=0.5,
                x=0.25,
                y=0.1,
                opacity=1,
                on_focus_lost_hide=False,
            ),
            DropDown(
                "proc-monitor",
                "gnome-system-monitor",
                width=0.55,
                height=0.6,
                x=0.225,
                y=0.1,
                opacity=1,
                on_focus_lost_hide=False,
            ),
            DropDown(
                "bluetooth",
                "blueman-manager",
                width=0.5,
                height=0.5,
                x=0.225,
                y=0.1,
                opacity=1,
                on_focus_lost_hide=False,
            ),
            DropDown(
                "music",
                myMusicPlayer.command,
                match=Match(wm_class=myMusicPlayer.wm_class),
                width=0.9,
                height=0.85,
                x=0.05,
                y=0.05,
                opacity=1,
                on_focus_lost_hide=False,
            ),
        ],
    ),
)
