cmake_minimum_required(VERSION 4.4)
project(Queue_contiguous C)

set(CMAKE_C_STANDARD 11)

add_executable(Queue_contiguous main.c
        queue.c)
