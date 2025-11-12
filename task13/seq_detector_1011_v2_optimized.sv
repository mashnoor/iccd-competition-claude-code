`timescale 1ns/1ns
module seq_detector_1011 (
    input  wire clk,
    input  wire rst_n,
    input  wire in_bit,
    output reg  detected
);
    localparam [2:0] S0 = 3'b000;
    localparam [2:0] S1 = 3'b001;
    localparam [2:0] S2 = 3'b010;
    localparam [2:0] S3 = 3'b011;
    localparam [2:0] S4 = 3'b100;

    reg [2:0] state;

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            state <= S0;
            detected <= 1'b0;
        end else begin
            detected <= (state == S4);
            case (state)
                S0: state <= in_bit ? S1 : S0;
                S1: state <= in_bit ? S1 : S2;
                S2: state <= in_bit ? S3 : S0;
                S3: state <= in_bit ? S4 : S2;
                S4: state <= in_bit ? S1 : S2;
                default: state <= S0;
            endcase
        end
    end

endmodule
