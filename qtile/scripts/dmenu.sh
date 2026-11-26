#!/bin/bash

load()
{
    cd ~/.config/qtile/scripts || exit 1
    export DMENU="rofi -sync -dmenu -i -p"
}

load_noi()
{
    cd ~/.config/qtile/scripts || exit 1
    export DMENU="rofi -sync -dmenu -i -no-custom -p"
}

main()
{
    case $1 in
    "kill")
        load
        ./dmenu-process-manager.sh
        ;;
    "output-switcher")
        load_noi
        ./dmenu-${1}.sh
        ;;
    "logout")
        load_noi
        ./dmenu-power-menu.sh
        ;;
    "unicode")
        load
        ./dmenu-${1}.sh
        ;;
    "screens")
        load_noi
        ./dmenu-${1}.sh
        ;;
    "vms")
        load
        ./dmenu-${1}.sh
        ;;
    "icon-color")
        load
        ./dmenu-${1}.sh
        ;;
    "wallpaper")
        load
        ./dmenu-${1}.sh 
        ;;   
    "git-repos")
        load
        ./dmenu-${1}.sh
        ;;
    "clipboard")
        load_noi
        cliphist list | $DMENU "Clipboard:" -display-columns 2 | cliphist decode | wl-copy
        ;;
    "clipboard-delete")
        load_noi
        cliphist list | $DMENU "Remove from Clipboard History:" -display-columns 2 | cliphist delete
        ;;
    "clipboard-clear")
        load_noi
        if [[ "$(echo -e "No\nYes" | $DMENU "Clear Clipboard History?")" == "Yes" ]]
        then
            cliphist wipe
        fi
        ;;
    "dmenu")
        load
        if [[ -n $2 ]]
        then
            $DMENU "$2"
        else
            exit 1
        fi
        ;;
    *)
        exit 1
    esac
}

main $1 $2
