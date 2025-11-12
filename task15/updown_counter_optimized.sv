module updown_counter (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        en,
    input  wire        up,
    output reg  [7:0]  count
);
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            count <= 8'd0;
        end else begin
            if (en) begin
                count <= up ? (count + 8'h01) : (count - 8'h01);
            end
        end
    end
endmodule
