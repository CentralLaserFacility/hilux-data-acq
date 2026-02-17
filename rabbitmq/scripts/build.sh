#!/bin/bash

set -eux

apt-get update &&\
    apt-get install -y --no-install-recommends rabbitmq-server


ADMIN_PSSWD=$1
NORMIE_PSSWD=$2
##################################################################
#/etc/default/rabbitmq-server
#/etc/rabbitmq/rabbitmq-env.conf
#
# ----------------------------------------------------------------
# rabbitmq-env.conf defaults:
# ----------------------------------------------------------------
#
# binds to all interfaces (IPv4 & 6) on port 5672, nodename RABBIT
# leaving these as they are
##################################################################


# In case extra config beyond the defaults are required, create and edit one or both of these
# two files (which are not created by package debian packages)

#[ -f /etc/rabbitmq/rabbitmq.conf ] || touch /etc/rabbitmq/rabbitmq.conf
#[ -f /etc/rabbitmq/advanced.config ] || touch /etc/rabbitmq/advanced.config

# Create user
rabbitmqctl add_user admin ${ADMIN_PSSWD}
rabbitmqctl add_user normie1 ${NORMIE_PSSWD}
rabbitmqctl add_user normie2 ${NORMIE_PSSWD}

# Create a virtual host
rabbitmqctl add_vhost 1

# Set tags
rabbitmqctl set_user_tags admin administrator

# Set permissions - allow everything
rabbitmqctl set_permissions --vhost 1 admin ".*" ".*" ".*"
rabbitmqctl set_permissions --vhost 1 normie1 "mock-data-producer" "amq.default" "^$"
rabbitmqctl set_permissions --vhost 1 normie2 "mock-data-producer" "^$" "mock-data-producer"



