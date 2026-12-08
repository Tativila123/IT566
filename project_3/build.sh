#!/bin/bash

#: Title        : build.sh
#: Date         : 8 December 2026
#: Author       : Tatiana Vila
#: Version      : 1.0
#: Description  : Build script for the Expense Tracker. I'm following the
#:                build.sh template from Professor Miller's clean_architecture example.
#: Options      : See display_usage

# Global Constants
# TOOLS: A list of required tools.
declare -r TOOLS="mysql git python pipenv"

# Global Variables
declare _confirm=1


check_tools() { 	## Check if required tools are installed
	echo "Checking for required tools..."
	for tool in $TOOLS
	do
		command -v $tool &> /dev/null && ([ $_confirm -eq 1 ] && echo "$tool: OK" || true) || (echo "$tool: MISSING"; exit 1);
	done
}


display_usage() {
	echo
	echo "-----------------------------------------"
	echo " Usage: ./`basename $0` [ --help | --checktools | no argument | --install | --runmain | --initialize_database ] "
	echo
	echo " Examples: ./`basename $0` --help                 # Show this usage message "
	echo "           ./`basename $0` --checktools           # Check for required tools "
	echo "           ./`basename $0`                        # Default: --checktools and --help "
	echo "           ./`basename $0` --install              # pipenv install "
	echo "           ./`basename $0` --runmain              # Run the app saving to JSON (default) "
	echo "           ./`basename $0` --runmain -s mysql     # Run the app saving to MySQL "
	echo "           ./`basename $0` --runmain -s both      # Run the app saving to JSON and MySQL "
	echo "           ./`basename $0` --initialize_database  # Drop and recreate the database "
}

default_action() {
 	check_tools
 	display_usage
}

runmain() {
    if [[ "$OSTYPE" == "linux-gnu"*  ]]; then  # Some flavor of Linux
	    pipenv run python3 src/main.py -c config/app_config.yaml "$@"
    elif [[ "$OSTYPE" == "darwin"*  ]]; then   # MacOS
        pipenv run python3 src/main.py -c config/app_config.yaml "$@"
    elif [[ "$OSTYPE" == "msys"* || "$OSTYPE" == "cygwin"* ]]; then	   # Windows via GitBash Terminal
        pipenv run python src/main.py -c config/app_config.yaml "$@"
    else
        echo "Unknown execution environment. Edit build.sh and add your os type to the runmain() method"
    fi
}

install() {
	pipenv install
}

initialize_database() {
	cd database
	source initialize_database.sh
	cd ..
}


process_arguments() {
	case $1 in
		--help) # Show the usage message
			display_usage
			;;

		--checktools) # Verify required development tools are installed
			check_tools
			;;

		--runmain) # Run main program with any extra options like -s mysql
			runmain "${@:2}"
			;;

		--install) # Install packages listed in Pipfile
			install
			;;

		--initialize_database) # Initialize the database: drop and recreate
			initialize_database
			;;

		*) 	# Otherwise, call default_action with all arguments
			default_action $@
	esac
}


main(){
	process_arguments "$@"
	exit 1
}


# Call main() with all command-line arguments
main "$@"