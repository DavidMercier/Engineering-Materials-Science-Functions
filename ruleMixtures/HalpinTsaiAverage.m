%% Copyright 2014 MERCIER David
function halpintsaiAverage = HalpinTsaiAverage(propM, propF, volumeFraction, shapeRatio, varargin)
%% Function giving the Halpin- Tsai average
% From F. Akhtar, Canadian Metallurgical Quarterly 2014 VOL 53 NO 3 253

% author: david9684@gmail.com

if nargin < 4
    shapeRatio = 1; % unitless
end

if nargin < 3
    volumeFraction = 0.3; % fraction in [0, 1]
end

if nargin < 2
    propF = 400; % Property of the reinforcement
end

if nargin < 1
    propM = 100; % Property of the matrix
end

if ~isnumeric(propM) || ~isscalar(propM) || ~isfinite(propM) || propM <= 0
    error('HalpinTsaiAverage:InvalidMatrixProperty', 'propM must be a positive finite scalar.');
end
if ~isnumeric(propF) || ~isscalar(propF) || ~isfinite(propF) || propF <= 0
    error('HalpinTsaiAverage:InvalidFiberProperty', 'propF must be a positive finite scalar.');
end
if ~isnumeric(shapeRatio) || ~isscalar(shapeRatio) || ~isfinite(shapeRatio) || shapeRatio <= 0
    error('HalpinTsaiAverage:InvalidShapeRatio', 'shapeRatio must be a positive finite scalar.');
end
if ~isnumeric(volumeFraction) || any(~isfinite(volumeFraction(:))) || any(volumeFraction(:) < 0) || any(volumeFraction(:) > 1)
    error('HalpinTsaiAverage:InvalidVolumeFraction', 'volumeFraction must contain finite values in [0, 1].');
end

q = ((propF./propM)-1) ./ ((propF./propM)+2*shapeRatio); 
halpintsaiAverage = propM .* (1+2*shapeRatio.*q.*volumeFraction) ./ (1-q*volumeFraction);

end