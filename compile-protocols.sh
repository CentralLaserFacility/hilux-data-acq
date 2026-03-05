#!/bin/env bash

protoc --proto_path=./protocols --python_out src/hilux_data_acq/protocols processor.proto

