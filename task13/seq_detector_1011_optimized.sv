`timescale 1ns/1ns
module seq_detector_1011 (
    input  wire clk,
    input  wire rst_n,
    input  wire in_bit,
    output reg  detected
);
    parameter [2:0] S0 = 3'd0;
    parameter [2:0] S1 = 3'd1;
    parameter [2:0] S2 = 3'd2;
    parameter [2:0] S3 = 3'd3;
    parameter [2:0] S4 = 3'd4;

    reg [2:0] state, next_state;

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n)
            state <= S0;
        else
            state <= next_state;
    end

    reg detected_next;

    always @(*) begin
        next_state = S0;
        detected_next = 1'b0;
        case (state)
            S0: next_state = in_bit ? S1 : S0;
            S1: next_state = in_bit ? S1 : S2;
            S2: next_state = in_bit ? S3 : S0;
            S3: next_state = in_bit ? S4 : S2;
            S4: begin
                detected_next = 1'b1;
                next_state = in_bit ? S1 : S2;
            end
            default: next_state = S0;
        endcase
    end

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n)
            detected <= 1'b0;
        else
            detected <= detected_next;
    end
endmodule
