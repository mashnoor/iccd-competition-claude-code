// ============================================================================
// Golden Reference Specification — Minimum Functional Requirements
// ----------------------------------------------------------------------------
// Detects a fixed input bit pattern and asserts 'sequence_detected' high
// exactly when the FSM enters the S4 state. Behavior, timing, and reset
// semantics must match the golden reference bit-for-bit. No change in outputs
// for any input sequence. Asynchronous active-low reset to IDLE is required.
// FSM transitions and observable outputs identical to original.
// ============================================================================
`timescale 1ns/1ns

module sequence_detector(
    input  clk,
    input  rst_n,
    input  data_in,
    output sequence_detected
);

    parameter IDLE = 5'b00001;
    parameter S1   = 5'b00010;
    parameter S2   = 5'b00100;
    parameter S3   = 5'b01000;
    parameter S4   = 5'b10000;

    reg [4:0] curr_state;
    reg [4:0] next_state;

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            curr_state <= IDLE;
        end else begin
            curr_state <= next_state;
        end
    end

    always @(*) begin
        case (curr_state)
            IDLE : next_state = data_in ? S1 : IDLE;
            S1   : next_state = data_in ? S1 : S2;
            S2   : next_state = data_in ? S1 : S3;
            S3   : next_state = data_in ? S4 : IDLE;
            S4   : next_state = data_in ? S1 : S2;
            default: next_state = IDLE;
        endcase
    end

    assign sequence_detected = (curr_state == S4);

endmodule
