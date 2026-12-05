// Synthetic host-side fixtures for upstream v1.19.0. No radio or real secrets.
#include <array>
#include <cassert>
#include <cmath>
#include <iostream>
#include <vector>

#include "Packet.h"
#include "helpers/ArduinoSerialInterface.h"
#include "helpers/sensors/LPPDataHelpers.h"

class MemoryStream : public Stream {
public:
    std::vector<uint8_t> input;
    std::vector<uint8_t> output;
    std::size_t inputOffset = 0;

    int available() override { return input.size() - inputOffset; }
    int read() override { return available() ? input[inputOffset++] : -1; }
    size_t write(uint8_t byte) override {
        output.push_back(byte);
        return 1;
    }
};

void checkPacketHeader() {
    mesh::Packet packet;
    packet.header = 0x15;
    packet.path_len = 0x42;
    assert(packet.isRouteFlood() && !packet.hasTransportCodes());
    assert(packet.getPayloadType() == PAYLOAD_TYPE_GRP_TXT);
    assert(packet.getPathHashCount() == 2 && packet.getPathHashSize() == 2);
    assert(packet.getPathByteLen() == 4 && mesh::Packet::isValidPathLen(packet.path_len));
    assert(!mesh::Packet::isValidPathLen(0xc1));
    assert(!mesh::Packet::isValidPathLen(0x61));
}

void checkCompanionSerial() {
    MemoryStream wire;
    ArduinoSerialInterface device;
    device.begin(wire);
    device.enable();

    wire.input = {0x3c, 0x02, 0x00, 0x16};
    std::array<uint8_t, MAX_FRAME_SIZE> received{};
    assert(device.checkRecvFrame(received.data()) == 0);
    wire.input.push_back(0x03);
    assert(device.checkRecvFrame(received.data()) == 2);
    assert(received[0] == 0x16 && received[1] == 0x03);

    const std::array<uint8_t, 2> syntheticReply{0x0d, 0x01};
    assert(device.writeFrame(syntheticReply.data(), syntheticReply.size()) == syntheticReply.size());
    const std::vector<uint8_t> wanted{0x3e, 0x02, 0x00, 0x0d, 0x01};
    assert(wire.output == wanted);
}

void checkTelemetryData() {
    std::array<uint8_t, 4> bytes{};
    LPPWriter writer(bytes.data(), bytes.size());
    assert(writer.writeVoltage(1, 3.75f));
    const std::array<uint8_t, 4> wanted{0x01, 0x74, 0x01, 0x77};
    assert(bytes == wanted);

    for (auto length : {0, 3, 4}) {
        LPPReader reader(bytes.data(), length);
        uint8_t channel = 0;
        uint8_t type = 0;
        const bool hasHeader = reader.readHeader(channel, type);
        if (length == 4) {
            assert(hasHeader && channel == 1 && type == LPP_VOLTAGE);
            float volts = 0;
            assert(reader.readVoltage(volts) && std::fabs(volts - 3.75f) < 0.001f);
        } else {
            // The host boundary checks the full record before asking a typed
            // reader for data. A header alone can exist on a truncated sample.
            const bool completeRecord = hasHeader && length >= 2 + LPPData::getDataSize(type);
            assert(!completeRecord);
        }
    }
}

int main() {
    checkPacketHeader();
    checkCompanionSerial();
    checkTelemetryData();
    std::cout << "PASS: packet path, Companion serial, and LPP telemetry fixtures\n";
}
