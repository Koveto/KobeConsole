import json
import random
import socket
import socketserver
import threading


RELAY_HOST = ""
RELAY_PORT = 5001

ROOM_CODE_LENGTH = 6

ROOMS = {}
ROOMS_LOCK = threading.Lock()


def encode_packet(
    packet
):

    return (
        json.dumps(
            packet
        )
        + "\n"
    ).encode(
        "utf-8"
    )


def get_packet_types_from_data(
    data
):

    packet_types = []

    try:

        text = (
            data.decode(
                "utf-8"
            )
        )

    except UnicodeDecodeError:

        return [
            "INVALID_UTF8"
        ]

    for line in text.split(
        "\n"
    ):

        if not line:

            continue

        try:

            packet = (
                json.loads(
                    line
                )
            )

        except json.JSONDecodeError:

            packet_types.append(
                "PARTIAL_OR_INVALID"
            )

            continue

        if not isinstance(
            packet,
            dict
        ):

            packet_types.append(
                "NON_DICT"
            )

            continue

        packet_types.append(
            str(
                packet.get(
                    "type",
                    "UNKNOWN"
                )
            )
        )

    if len(
        packet_types
    ) == 0:

        packet_types.append(
            "PARTIAL_DATA"
        )

    return packet_types


def generate_room_code():

    characters = (
        "ABCDEFGHJKLMNPQRSTUVWXYZ"
    )

    while True:

        room_code = "".join(

            random.choice(
                characters
            )

            for _ in range(
                ROOM_CODE_LENGTH
            )
        )

        with ROOMS_LOCK:

            if (
                room_code
                not in ROOMS
            ):

                return room_code


def configure_relay_socket(
    sock
):

    if sock is None:

        return

    try:

        sock.setsockopt(
            socket.IPPROTO_TCP,
            socket.TCP_NODELAY,
            1
        )

    except OSError:

        pass

    try:

        sock.setsockopt(
            socket.SOL_SOCKET,
            socket.SO_KEEPALIVE,
            1
        )

    except OSError:

        pass


def send_relay_data(
    sock,
    data,
    send_lock,
    room_code,
    destination_name
):

    if sock is None:

        return False

    if not isinstance(
        data,
        bytes
    ):

        return False

    packet_types = (
        get_packet_types_from_data(
            data
        )
    )

    try:

        with send_lock:

            sock.sendall(
                data
            )

    except OSError as error:

        print(
            (
                f"[{room_code}] "
                f"SEND TO {destination_name} FAILED: "
                f"{error}"
            ),
            flush=True
        )

        return False

    print(
        (
            f"[{room_code}] "
            f"SENT TO {destination_name}: "
            f"{packet_types}"
        ),
        flush=True
    )

    return True


def send_relay_packet(
    sock,
    packet,
    send_lock,
    room_code,
    destination_name
):

    return (
        send_relay_data(
            sock=(
                sock
            ),
            data=(
                encode_packet(
                    packet
                )
            ),
            send_lock=(
                send_lock
            ),
            room_code=(
                room_code
            ),
            destination_name=(
                destination_name
            )
        )
    )


def receive_first_packet(
    request
):

    buffer = ""

    while "\n" not in buffer:

        data = (
            request.recv(
                4096
            )
        )

        if data == b"":

            return None

        buffer += (
            data.decode(
                "utf-8"
            )
        )

        if len(
            buffer
        ) > 16384:

            return None

    line, remainder = (
        buffer.split(
            "\n",
            1
        )
    )

    if not line:

        return None

    try:

        packet = (
            json.loads(
                line
            )
        )

    except json.JSONDecodeError:

        return None

    if not isinstance(
        packet,
        dict
    ):

        return None

    return (
        packet,
        remainder
    )


class RelayRoom:

    def __init__(
        self,
        room_code,
        host_socket
    ):

        self.room_code = (
            room_code
        )

        self.host_socket = (
            host_socket
        )

        self.join_socket = None

        self.host_send_lock = (
            threading.Lock()
        )

        self.join_send_lock = (
            threading.Lock()
        )

        self.closed = False


class RelayRequestHandler(
    socketserver.BaseRequestHandler
):

    def handle(
        self
    ):

        room = None
        is_host = False
        remainder = ""

        configure_relay_socket(
            self.request
        )

        print(
            (
                "Relay connection from "
                f"{self.client_address}"
            ),
            flush=True
        )

        try:

            first_result = (
                receive_first_packet(
                    self.request
                )
            )

            if first_result is None:

                print(
                    (
                        "Connection closed before "
                        "a valid first packet"
                    ),
                    flush=True
                )

                return

            first_packet, remainder = (
                first_result
            )

            packet_type = (
                first_packet.get(
                    "type"
                )
            )

            if packet_type == "CREATE_ROOM":

                room, is_host = (
                    self.create_room()
                )

            elif packet_type == "JOIN_ROOM":

                room_code = str(
                    first_packet.get(
                        "room_code",
                        ""
                    )
                ).strip().upper()

                room, is_host = (
                    self.join_room(
                        room_code
                    )
                )

            else:

                temporary_lock = (
                    threading.Lock()
                )

                send_relay_packet(
                    sock=(
                        self.request
                    ),
                    packet={
                        "type": "ONLINE_ERROR",
                        "message": "INVALID REQUEST"
                    },
                    send_lock=(
                        temporary_lock
                    ),
                    room_code=(
                        "NO_ROOM"
                    ),
                    destination_name=(
                        "CLIENT"
                    )
                )

                return

            if room is None:

                return

            if remainder:

                self.forward_data(
                    room=room,
                    is_host=is_host,
                    data=(
                        remainder.encode(
                            "utf-8"
                        )
                    )
                )

            self.forward_loop(
                room,
                is_host
            )

        except (
            ConnectionError,
            OSError,
            UnicodeDecodeError,
            json.JSONDecodeError
        ) as error:

            if room is None:

                room_name = (
                    "NO_ROOM"
                )

            else:

                room_name = (
                    room.room_code
                )

            side_name = (
                "HOST"
                if is_host
                else
                "JOINER"
            )

            print(
                (
                    f"[{room_name}] "
                    f"{side_name} HANDLER ERROR: "
                    f"{error}"
                ),
                flush=True
            )

        finally:

            if room is not None:

                self.leave_room(
                    room,
                    is_host
                )

    def create_room(
        self
    ):

        room_code = (
            generate_room_code()
        )

        room = (
            RelayRoom(
                room_code,
                self.request
            )
        )

        with ROOMS_LOCK:

            ROOMS[
                room_code
            ] = room

        sent = (
            send_relay_packet(
                sock=(
                    self.request
                ),
                packet={
                    "type": "ROOM_CREATED",
                    "room_code": room_code
                },
                send_lock=(
                    room.host_send_lock
                ),
                room_code=(
                    room_code
                ),
                destination_name=(
                    "HOST"
                )
            )
        )

        if not sent:

            with ROOMS_LOCK:

                if (
                    ROOMS.get(
                        room_code
                    )
                    is room
                ):

                    del ROOMS[
                        room_code
                    ]

            return (
                None,
                True
            )

        print(
            (
                f"[{room_code}] "
                "ROOM CREATED"
            ),
            flush=True
        )

        return (
            room,
            True
        )

    def join_room(
        self,
        room_code
    ):

        with ROOMS_LOCK:

            room = (
                ROOMS.get(
                    room_code
                )
            )

            if (
                room is None
                or
                room.closed
            ):

                temporary_lock = (
                    threading.Lock()
                )

                send_relay_packet(
                    sock=(
                        self.request
                    ),
                    packet={
                        "type": "ONLINE_ERROR",
                        "message": "ROOM NOT FOUND"
                    },
                    send_lock=(
                        temporary_lock
                    ),
                    room_code=(
                        room_code
                    ),
                    destination_name=(
                        "JOINER"
                    )
                )

                return (
                    None,
                    False
                )

            if (
                room.join_socket
                is not None
            ):

                send_relay_packet(
                    sock=(
                        self.request
                    ),
                    packet={
                        "type": "ONLINE_ERROR",
                        "message": "ROOM IS FULL"
                    },
                    send_lock=(
                        room.join_send_lock
                    ),
                    room_code=(
                        room_code
                    ),
                    destination_name=(
                        "JOINER"
                    )
                )

                return (
                    None,
                    False
                )

            room.join_socket = (
                self.request
            )

        configure_relay_socket(
            room.join_socket
        )

        join_notified = (
            send_relay_packet(
                sock=(
                    room.join_socket
                ),
                packet={
                    "type": "MATCH_FOUND",
                    "room_code": room_code,
                    "is_host": False
                },
                send_lock=(
                    room.join_send_lock
                ),
                room_code=(
                    room_code
                ),
                destination_name=(
                    "JOINER"
                )
            )
        )

        if not join_notified:

            with ROOMS_LOCK:

                if (
                    room.join_socket
                    is self.request
                ):

                    room.join_socket = None

            return (
                None,
                False
            )

        host_notified = (
            send_relay_packet(
                sock=(
                    room.host_socket
                ),
                packet={
                    "type": "MATCH_FOUND",
                    "room_code": room_code,
                    "is_host": True
                },
                send_lock=(
                    room.host_send_lock
                ),
                room_code=(
                    room_code
                ),
                destination_name=(
                    "HOST"
                )
            )
        )

        if not host_notified:

            send_relay_packet(
                sock=(
                    room.join_socket
                ),
                packet={
                    "type": "ONLINE_ERROR",
                    "message": "HOST DISCONNECTED"
                },
                send_lock=(
                    room.join_send_lock
                ),
                room_code=(
                    room_code
                ),
                destination_name=(
                    "JOINER"
                )
            )

            return (
                None,
                False
            )

        print(
            (
                f"[{room_code}] "
                "MATCH FOUND"
            ),
            flush=True
        )

        return (
            room,
            False
        )

    def get_peer_information(
        self,
        room,
        is_host
    ):

        if is_host:

            return (
                room.join_socket,
                room.join_send_lock,
                "JOINER"
            )

        return (
            room.host_socket,
            room.host_send_lock,
            "HOST"
        )

    def forward_data(
        self,
        room,
        is_host,
        data
    ):

        (
            peer_socket,
            peer_send_lock,
            peer_name
        ) = (
            self.get_peer_information(
                room,
                is_host
            )
        )

        source_name = (
            "HOST"
            if is_host
            else
            "JOINER"
        )

        packet_types = (
            get_packet_types_from_data(
                data
            )
        )

        print(
            (
                f"[{room.room_code}] "
                f"RECEIVED FROM {source_name}: "
                f"{packet_types}"
            ),
            flush=True
        )

        if peer_socket is None:

            print(
                (
                    f"[{room.room_code}] "
                    f"NO {peer_name} SOCKET; "
                    "DATA NOT FORWARDED"
                ),
                flush=True
            )

            return False

        return (
            send_relay_data(
                sock=(
                    peer_socket
                ),
                data=(
                    data
                ),
                send_lock=(
                    peer_send_lock
                ),
                room_code=(
                    room.room_code
                ),
                destination_name=(
                    peer_name
                )
            )
        )

    def forward_loop(
        self,
        room,
        is_host
    ):

        source_name = (
            "HOST"
            if is_host
            else
            "JOINER"
        )

        self.request.settimeout(
            0.5
        )

        while True:

            if room.closed:

                return

            try:

                data = (
                    self.request.recv(
                        8192
                    )
                )

            except socket.timeout:

                continue

            except OSError as error:

                print(
                    (
                        f"[{room.room_code}] "
                        f"{source_name} RECEIVE FAILED: "
                        f"{error}"
                    ),
                    flush=True
                )

                return

            if data == b"":

                print(
                    (
                        f"[{room.room_code}] "
                        f"{source_name} CLOSED CONNECTION"
                    ),
                    flush=True
                )

                return

            forwarded = (
                self.forward_data(
                    room,
                    is_host,
                    data
                )
            )

            if not forwarded:

                print(
                    (
                        f"[{room.room_code}] "
                        f"FORWARD FROM {source_name} FAILED"
                    ),
                    flush=True
                )

                return

    def leave_room(
        self,
        room,
        is_host
    ):

        peer_socket = None
        peer_send_lock = None
        peer_name = None

        leaving_name = (
            "HOST"
            if is_host
            else
            "JOINER"
        )

        with ROOMS_LOCK:

            if room.closed:

                return

            room.closed = True

            if is_host:

                peer_socket = (
                    room.join_socket
                )

                peer_send_lock = (
                    room.join_send_lock
                )

                peer_name = (
                    "JOINER"
                )

            else:

                peer_socket = (
                    room.host_socket
                )

                peer_send_lock = (
                    room.host_send_lock
                )

                peer_name = (
                    "HOST"
                )

            if (
                ROOMS.get(
                    room.room_code
                )
                is room
            ):

                del ROOMS[
                    room.room_code
                ]

        print(
            (
                f"[{room.room_code}] "
                f"{leaving_name} LEFT; "
                "ROOM CLOSED"
            ),
            flush=True
        )

        if (
            peer_socket is not None
            and
            peer_send_lock is not None
        ):

            send_relay_packet(
                sock=(
                    peer_socket
                ),
                packet={
                    "type": "DISCONNECT"
                },
                send_lock=(
                    peer_send_lock
                ),
                room_code=(
                    room.room_code
                ),
                destination_name=(
                    peer_name
                )
            )


class ThreadedRelayServer(
    socketserver.ThreadingMixIn,
    socketserver.TCPServer
):

    allow_reuse_address = True
    daemon_threads = True


def main():

    server_address = (
        RELAY_HOST,
        RELAY_PORT
    )

    with ThreadedRelayServer(
        server_address,
        RelayRequestHandler
    ) as server:

        print(
            (
                "Online relay listening "
                f"on port {RELAY_PORT}"
            ),
            flush=True
        )

        server.serve_forever()


if __name__ == "__main__":

    main()